import Foundation
import Speech

let args = CommandLine.arguments
guard args.count >= 3 else {
    FileHandle.standardError.write("usage: Listening <in.wav> <out.json> [locale,locale]\n".data(using: .utf8)!)
    exit(2)
}
let input = URL(fileURLWithPath: args[1])
let output = URL(fileURLWithPath: args[2])
// Best first. The first one this Mac can recognise on its own is used.
let localeIds = (args.count > 3 ? args[3] : "en-US").split(separator: ",").map(String.init)

var task: SFSpeechRecognitionTask?

func finish(_ obj: [String: String]) -> Never {
    if let data = try? JSONSerialization.data(withJSONObject: obj) {
        try? data.write(to: output, options: .atomic)
    }
    exit(0)
}

func recognize(_ at: Int = 0) {
    guard at < localeIds.count else {
        finish(["error": "This Mac cannot recognise \(localeIds.joined(separator: ", ")) on its own.",
                "code": "locale"])
    }
    guard let r = SFSpeechRecognizer(locale: Locale(identifier: localeIds[at])),
          r.supportsOnDeviceRecognition else {
        recognize(at + 1)
        return
    }
    let req = SFSpeechURLRecognitionRequest(url: input)
    req.requiresOnDeviceRecognition = true
    req.shouldReportPartialResults = false
    if #available(macOS 13, *) { req.addsPunctuation = true }
    task = r.recognitionTask(with: req) { result, error in
        if let result = result, result.isFinal {
            finish(["text": result.bestTranscription.formattedString])
        }
        if let error = error as NSError? {
            if error.code == 1110 { finish(["text": ""]) }
            // The Mac knows the language but has not downloaded it.
            if error.code == 1101 {
                DispatchQueue.main.async { recognize(at + 1) }
                return
            }
            finish(["error": error.localizedDescription, "code": "recognizer"])
        }
    }
}

switch SFSpeechRecognizer.authorizationStatus() {
case .authorized:
    recognize()
case .notDetermined:
    SFSpeechRecognizer.requestAuthorization { status in
        if status == .authorized {
            DispatchQueue.main.async { recognize() }
        } else {
            finish(["error": "Speech Recognition is not allowed.", "code": "denied"])
        }
    }
default:
    finish(["error": "Speech Recognition is not allowed.", "code": "denied"])
}

DispatchQueue.main.asyncAfter(deadline: .now() + 120) {
    finish(["error": "No answer from the recognizer.", "code": "timeout"])
}
dispatchMain()
