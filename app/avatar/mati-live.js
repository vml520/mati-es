// Mati, lifelike: plays the reel, paints him, and moves him between moods.
//
//   const mati = new MatiLive(canvas, { src: "reel.mp4", map: REEL, color: "purple" });
//   mati.mood("thinking");      // and he stays there until told otherwise
//   mati.mood("idle");          // he leaves from the exact pose he is in
//   mati.once("excited");       // plays through, then goes on with his mood
//   mati.color("black");
//   mati.mood("asleep");        // moonlit water, without him. Also "away", "locked"
//
// Needs mati-water.js, which draws the water, loaded first.
//
// THE REEL is one video. Every frame holds four grey pictures: light, outline,
// gills and mouth, eyes. For each mood it has `go` (into the pose and out
// again), `back` (into the pose, reversed) and `hold` (a long, uneven drift
// inside the pose, which closes on itself).
//
// ⚠️ NOTHING WAITS FOR HIM. mood() returns at once. A reply is shown the moment
// it exists, and he catches up; he must never hold words back to finish a move.
//
// Two copies of the reel are used. One plays while the other is moved to where
// it is needed next, and then they change over.
(function () {
  // Each color is [skin, gills and mouth]. ⚠️ A NEW COLOR ALSO NEEDS its name
  // in `config.AVATAR_COLORS`, a choice in Settings and its still pictures.
  const COLORS = {
    purple: [[112, 62, 150], [236, 142, 208]],
    black: [[50, 48, 59], [236, 142, 208]],
    pink: [[240, 186, 198], [222, 78, 112]],
    red: [[158, 32, 36], [232, 176, 64]],
    jade: [[10, 78, 50], [178, 92, 70]],
    gold: [[224, 176, 72], [184, 34, 40]],
    blue: [[66, 120, 186], [120, 208, 224]]
  };
  const PAINT = `precision highp float; varying vec2 p;
    uniform float here; ` + window.MATI_WATER + `
    uniform sampler2D a, b; uniform float m; uniform vec3 skin, gill;
    vec4 him(sampler2D t, vec2 at) { vec2 q = clamp(at, .004, .996) * .5;
      return vec4(texture2D(t, q).r, texture2D(t, q + vec2(.5, 0.)).r,
                  texture2D(t, q + vec2(0., .5)).r, texture2D(t, q + .5).r); }
    void main() {
      vec4 h = mix(him(a, p), him(b, p), m);
      float L = h.x, A = smoothstep(.03, .97, h.y);
      float dark = step((skin.r + skin.g + skin.b) / 3., .3);
      vec3 body = skin * pow(min(L / .78, 1.3), mix(1.15, 1.5, dark));
      float wet = smoothstep(.84, .97, L) * step(.96, A) * mix(.34, .30, dark);
      body = body * (1. - wet) + wet;
      float g = min(L / .60, 1.45), s = smoothstep(1.15, 1.45, g) * .35;
      vec3 pink = gill * pow(g, 1.1) * (1. - s) + s;
      vec3 skinned = mix(mix(body, pink, h.z), vec3(L), h.w);
      // He is lit by the same light as the water. Under the moon: blue where he is
      // in shadow, a silver edge toward the moon, and ripples of light on his skin.
      if (light.y > .004) {
        vec2 to = normalize(vec2(.615, .10) - p);
        float beyond = mix(him(a, p + to * .009), him(b, p + to * .009), m).y;
        float edge = clamp(h.y - beyond, 0., 1.) * smoothstep(.62, .40, p.y);
        float tone = dot(skinned, vec3(.30, .55, .15)), form = smoothstep(.30, .82, L);
        float toward = smoothstep(.62, .05, length((p - vec2(.615, .17)) * vec2(1., .82)));
        float vivid = smoothstep(.62, .85, 1. - min(skin.r, min(skin.g, skin.b)) / max(skin.r, max(skin.g, skin.b)));
        vec3 night = skinned * mix(vec3(.20, .25, .50), vec3(.66, .64, .88), form * (.40 + .60 * toward));
        night += vec3(.008, .026, .085) * (1. - form) + mix(vec3(.0, .030, .075), vec3(.0, .030, .020), vivid) * tone     // jade stays green
          + vec3(.022, .036, .070) * dark * (1. - vivid) * L;                           // so black is not lost in the dark
        // Moonlight through the moving surface: small soft flecks that come and go,
        // lying flatter toward the top of his head, where it curves away.
        vec2 q = vec2(p.x + (ns(p * 7. + t * .10) - .5) * .05, p.y + L * .03);
        float one = fb(vec2(q.x * 17. + t * .15, q.y * 40. - t * .09)), two = fb(vec2(q.x * 26. - t * .12, q.y * 58. + t * .17) + 9.);
        float glint = pow(clamp(one * two * 2.35 - .12, 0., 1.), 3.4) * smoothstep(.25, .75, ns(p * 6. - t * .22));
        night += vec3(.52, .70, 1.) * glint / (1. + glint * .9) * form * (.14 + .54 * toward) * (1. - h.w) * smoothstep(.62, .24, p.y);
        night += vec3(.62, .78, 1.) * edge * (.16 + .42 * toward);
        skinned = mix(skinned, night, light.y);
      }
      skinned *= mix(vec3(1.), vec3(.30, .36, .55), light.z);
      gl_FragColor = vec4(mix(water(p), skinned, A * here), 1.); }`;

  // Where he is not seen, and the light in each. Dreaming is by moonlight too.
  const EMPTY = { asleep: [0, 1, 0, 0], away: [0, 0, 1, 0], locked: [0, 0, 0, 1] };
  const DAY = [1, 0, 0, 0], MOON = [0, 1, 0, 0];

  class MatiLive {
    constructor(canvas, o) {
      this.map = o.map; this.fps = o.map.fps; this.want = "idle"; this.act = null;
      this.now = null; this.job = 0; this.fade = null; this.empty = null; this.opening = 0; this.here = 0; this.lid = 0; this.light = DAY.slice(); this.last = 0; this.began = performance.now(); this.onpart = o.onpart || (() => {}); this.onstuck = o.onstuck || (() => {}); this.quiet = this.resting = false;
      this.v = [0, 1].map(() => {
        const v = document.createElement("video");
        v.muted = true; v.playsInline = true; v.preload = "auto"; v.src = o.src;
        v.style.cssText = "position:fixed;left:0;top:0;width:2px;height:2px;opacity:.01;pointer-events:none";
        v.addEventListener("error", () => this.onstuck("the reel did not load"));
        document.body.append(v); return v;
      });
      document.addEventListener("visibilitychange", () => this.rest());
      this.on = 0; this.rest(); this.gl(canvas, o.zoom || .9); this.color(o.color);
      this.tick = this.tick.bind(this); requestAnimationFrame(this.tick);
    }
    color(name) { this.paint = COLORS[name] || COLORS.purple; }
    /** He goes to this mood, and stays. */
    mood(name) {
      if (EMPTY[name]) {
        if (this.empty === name) return;
        this.empty = name; this.opening = 0; this.act = this.look = null;
        if (this.want !== "idle") { this.want = "idle"; this.leave(); }
        return;
      }
      if (this.empty) {                                          // he comes back
        if (this.empty === "locked") this.opening = performance.now();   // the shell opens first
        this.empty = null; this.want = this.map.moods[name] && this.map.moods[name].hold ? name : "idle";
        if (this.v[this.on].paused && this.now) { this.now.mood = "idle"; this.now.out = false; }
        this.enter(0); return;
      }
      if (!this.map.moods[name] || !this.map.moods[name].hold) name = "idle";
      if (name === this.want && !this.act && !this.look) return;
      this.want = name; this.act = null; this.look = null; this.leave(); }
    /** He does this once, then goes on with his mood. */
    once(name) {
      if (this.empty) return;
      if (this.opening) { setTimeout(() => this.once(name), 2600); return; }   // after the shell
      this.act = name; this.leave();
    }

    /** While resting, he turns to look at something for a few seconds. */
    glance(secs) {
      if (this.want !== "idle" || this.act || !this.now || this.now.mood !== "idle") return;
      this.look = "turn"; this.lookUntil = performance.now() + (secs || 3 + Math.random() * 5) * 1000; this.leave();
    }

    // ── where he is ──────────────────────────────────────────────────────
    get video() { return this.v[this.on]; }
    frame() { return this.video.currentTime * this.fps - this.now.at; }
    /** Which frame of the filmed clip he looks like at this moment. */
    pose() {
      const n = this.now, m = this.map.moods[n.mood], f = Math.max(0, this.frame());
      if (n.part === "go") return f;
      if (n.part === "back") return m.b + 1 - f;
      const x = f / 6, i = Math.min(Math.floor(x), m.path.length - 1), j = (i + 1) % m.path.length;
      return m.path[i] + (m.path[j] - m.path[i]) * (x - i);
    }
    next() { return this.act || this.look || this.want; }

    // ── what he does next ────────────────────────────────────────────────
    /** Called when he is wanted elsewhere: he goes from the pose he is in. */
    leave() {
      const n = this.now; if (!n) return;
      if (n.mood === "idle") return this.enter(.35);
      if (n.mood === this.next() && n.mood !== "excited") {
        // Called back while on his way out: turn round if he can, else finish first.
        if (n.out && n.part === "back") this.cut(n.mood, "go", this.pose(), .14);
        return;
      }
      if (n.mood === "excited" || n.out) return;                 // already returning to rest
      const m = this.map.moods[n.mood], p = this.pose();
      const back = n.mood === "dreaming" || p < m.a;
      this.cut(n.mood, back ? "back" : "go", back ? m.b + 1 - p : p, .14, { out: true, rate: n.mood === "dreaming" ? 1.2 : 1.45 });
    }
    enter(fade) {
      const to = this.next();
      if (to === "idle") return this.cut("idle", "hold", 0, fade);
      this.cut(to, "go", 0, fade, { rate: 1.15 });
    }
    /** He has come to the end of a part. */
    ended() {
      const n = this.now;
      if (n.mood === "excited") { this.act = null; return this.enter(.25); }
      if (n.out) return this.enter(.25);
      this.cut(n.mood, "hold", 0, .12);
    }
    /** Move the spare copy into place, then change over to it. */
    cut(mood, part, from, fade, o = {}) {
      const job = ++this.job, i = 1 - this.on, v = this.v[i], [at, len] = this.map.moods[mood][part];
      this.moving = true; v.pause();
      const go = () => {
        if (job !== this.job) return;
        v.playbackRate = o.rate || 1;
        const start = () => {
          if (job !== this.job || !this.moving) return;
          this.on = i; this.now = { mood, part, at, len, out: !!o.out }; this.moving = false;
          if (this.resting) v.pause();
          this.fade = { from: performance.now(), ms: fade * 1000 }; this.onpart(mood, part, !!o.out);
          if (mood === "idle" && this.next() !== "idle") this.enter(.35);     // asked for on the way here
        };
        // ⚠️ PLAYING IS SEEN, NOT ONLY ANNOUNCED. After a jump, WebKit can play on
        // without ever settling play(), and he would be stuck between two moods.
        this.starting = { v, from: v.currentTime, start };
        const p = v.play(); p ? p.then(start, (e) => {
            if (job !== this.job || e.name !== "NotAllowedError") return;
            this.moving = false; this.asleep = true; this.onstuck("the browser wants a click first");
          }) : start();
      };
      v.addEventListener("seeked", go, { once: true });
      v.currentTime = (at + Math.max(0, Math.min(from, len - 2)) + .5) / this.fps;
    }
    start() { this.asleep = false; this.enter(0); }

    /** Stop all work while nobody can see him. He goes on from the same pose. */
    rest(quiet) {
      if (quiet !== undefined) this.quiet = quiet;
      const on = this.quiet || document.hidden;
      if (on === this.resting) return;
      this.resting = on;
      if (on) this.v.forEach((v) => v.pause());
      else if (this.now && !this.empty) (this.moving ? this.v[1 - this.on] : this.video).play().catch(() => {});
    }

    // ── painting ─────────────────────────────────────────────────────────
    gl(canvas, zoom) {
      const g = this.g = canvas.getContext("webgl", { alpha: false, powerPreference: "low-power" });
      if (!g) throw new Error("no WebGL");
      const P = g.createProgram(), top = ((1 - zoom) / 2 + .02).toFixed(3), side = ((1 - zoom) / 2).toFixed(3);
      for (const [k, s] of [[g.VERTEX_SHADER, `attribute vec2 v; varying vec2 p; void main() { p = (vec2(v.x, -v.y) * .5 + .5) * ${zoom.toFixed(3)} + vec2(${side}, ${top}); gl_Position = vec4(v, 0., 1.); }`], [g.FRAGMENT_SHADER, PAINT]]) {
        const x = g.createShader(k); g.shaderSource(x, s); g.compileShader(x);
        if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x));
        g.attachShader(P, x);
      }
      g.linkProgram(P); g.useProgram(P);
      g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer());
      g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
      const at = g.getAttribLocation(P, "v"); g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 2, g.FLOAT, false, 0, 0);
      this.tex = [0, 1].map((i) => { const t = g.createTexture(); g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, t);
        for (const [k, x] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D, k, x);
        g.texImage2D(g.TEXTURE_2D, 0, g.LUMINANCE, 1, 1, 0, g.LUMINANCE, g.UNSIGNED_BYTE, new Uint8Array([0])); return t; });
      this.u = {}; for (const n of ["a", "b", "m", "skin", "gill", "t", "light", "lid", "here"]) this.u[n] = g.getUniformLocation(P, n);
      g.uniform1i(this.u.a, 0); g.uniform1i(this.u.b, 1);
    }
    show(i) { const v = this.v[i], g = this.g; if (v.readyState < 2 || v.seeking) return;
      g.activeTexture(g.TEXTURE0 + i); g.texImage2D(g.TEXTURE_2D, 0, g.LUMINANCE, g.LUMINANCE, g.UNSIGNED_BYTE, v); }
    /** Ease the light, the shell and how much of him is seen. Returns true once he is gone. */
    ease(t, dt) {
      const opening = this.opening && t - this.opening < 2300, slow = (secs) => 1 - Math.exp(-dt / secs);
      const to = opening ? EMPTY.locked : this.empty ? EMPTY[this.empty]
        : (this.now && this.now.mood === "dreaming" && !this.now.out) || this.want === "dreaming" ? MOON : DAY;
      for (let i = 0; i < 4; i++) this.light[i] += (to[i] - this.light[i]) * slow(opening ? .3 : this.opening ? .55 : 1.1);
      this.lid += ((opening || (this.opening && this.light[3] > .02) ? 1 : 0) - this.lid) * slow(.42);
      if (this.opening && !opening && this.light[3] < .02) this.opening = 0;
      const seen = !this.empty && !opening && this.now ? 1 : 0;
      this.here += (seen - this.here) * slow(seen ? .45 : .7);
      return !seen && this.here < .01;
    }
    tick(t) {
      requestAnimationFrame(this.tick);
      const s0 = this.starting;
      if (s0 && this.moving && !s0.v.seeking && s0.v.currentTime > s0.from + .02) s0.start();
      if (this.resting) return;
      const gone = this.here < .01 && (this.empty || this.opening);
      if (t - this.last < (gone ? 62 : 38)) return;              // 24 pictures a second, 15 for water alone
      const dt = Math.min(.2, (t - this.last) / 1000); this.last = t;
      const g = this.g, [s, k] = this.paint;
      if (this.ease(t, dt) && this.empty && !this.moving) this.v.forEach((v) => v.pause());   // nothing to play
      let e = 1;
      if (this.now) {
        let done = 1;
        if (this.fade) { done = this.fade.ms ? Math.min(1, (t - this.fade.from) / this.fade.ms) : 1;
          if (done >= 1) { this.fade = null; if (!this.moving) this.v[1 - this.on].pause(); } }
        if (this.here > .004) { this.show(this.on); if (this.fade) this.show(1 - this.on); }
        e = done * done * (3 - 2 * done);
      } else if (!this.moving && !this.asleep && !this.empty && this.v[1 - this.on].readyState >= 2) this.enter(0);
      g.viewport(0, 0, g.drawingBufferWidth, g.drawingBufferHeight);
      g.uniform1f(this.u.m, this.on ? e : 1 - e);
      g.uniform3f(this.u.skin, s[0] / 255, s[1] / 255, s[2] / 255); g.uniform3f(this.u.gill, k[0] / 255, k[1] / 255, k[2] / 255);
      g.uniform1f(this.u.t, (t - this.began) / 1000 % 3600 + 20); g.uniform4fv(this.u.light, this.light);
      g.uniform1f(this.u.lid, this.lid); g.uniform1f(this.u.here, this.now ? this.here : 0);
      g.drawArrays(g.TRIANGLES, 0, 3);
      if (!this.now || this.empty) { this.glanceAt = 0; if (!this.now || this.here < .01) return; }

      const n = this.now, m = this.map.moods[n.mood], f = this.frame();
      if (n.part === "go" && !n.out && m.hold) {                 // arriving: slow into the pose, then stay
        this.video.playbackRate = Math.max(.35, Math.min(1.15, (m.a - f) / 13));
        if (!this.moving && f >= m.a - 1) this.ended();
      } else if (!this.moving && f >= n.len - 3) this.ended();
      if (f > n.len + 4) this.video.pause();                     // never run on into the next part
      if (this.look && t > this.lookUntil) { this.look = null; this.leave(); }
      if (n.mood !== "idle" || this.want !== "idle" || this.empty) this.glanceAt = 0;
      else if (!this.glanceAt) this.glanceAt = t + 25000 + Math.random() * 65000;
      else if (t > this.glanceAt) { this.glanceAt = 0; this.glance(); }
    }
  }
  window.MatiLive = MatiLive; window.MATI_LIVE_COLORS = COLORS;
})();
