// The water Mati lives in. One place, seen in different light.
//
//   day     his usual water              moon     asleep: a full moon above
//   dark    away: no moon, only stars    shell    locked: a closed shell, lit from inside
//
// Drawn by the graphics chip from nothing, so there are no pictures to load.
// `water(p, t)` returns the color at p, where (0,0) is the top left and y goes
// down. The four lights are weights, so one can turn slowly into another.
window.MATI_WATER = `
  uniform float t; uniform vec4 light; uniform float lid;   // day, moon, dark, shell; how far the shell is open
  float h1(float n) { return fract(sin(n * 91.3458) * 47453.5453); }
  float h2(vec2 q) { q = fract(q * vec2(123.34, 456.21)); q += dot(q, q + 45.32); return fract(q.x * q.y); }
  float ns(vec2 q) { vec2 i = floor(q), f = fract(q); f = f * f * (3. - 2. * f);
    return mix(mix(h2(i), h2(i + vec2(1., 0.)), f.x), mix(h2(i + vec2(0., 1.)), h2(i + 1.), f.x), f.y); }
  float fb(vec2 q) { return ns(q) * .55 + ns(q * 2.1 + 7.) * .3 + ns(q * 4.3 + 3.) * .15; }

  // Reeds: tall blades that lean and sway more toward the tip.
  float reeds(vec2 p, float seed, float count, float tall, float wide, float soft, float floorY, float clear) {
    float m = 0.;
    for (float i = 0.; i < 9.; i++) {
      if (i >= count) break;
      float a = h1(i + seed), b = h1(i * 3.7 + seed + 11.), x = (i + .15 + .7 * a) / count;
      x = x * 1.16 - .08;
      x = .5 + (x - .5) * (1. - clear) / .58 + (x < .5 ? -clear : clear) * .5;   // the middle is his
      float out_ = x < .5 ? -1. : 1.;
      float up = (floorY - p.y) / (tall * (.55 + .6 * b));
      if (up < -.05 || up > 1.) continue;
      float k = max(up, 0.);
      float c = x + (out_ * .05 + (b - .5) * .24) * k * k + .03 * sin(k * 3. + a * 9.) * k + sin(t * (.35 + .2 * a) + a * 40. + k * 2.2) * .020 * k * k;
      float w = wide * (.6 + .7 * a) * pow(1. - k, .75);
      m = max(m, (1. - smoothstep(w, w + soft, abs(p.x - c))) * smoothstep(1., .90, k));
    }
    return m;
  }
  float fish(vec2 p, float n) {
    float dir = h1(n) > .5 ? 1. : -1., sp = .010 + .012 * h1(n + 5.);
    float x = fract(h1(n + 2.) + t * sp) * 1.5 - .25; if (dir < 0.) x = 1. - x;
    vec2 q = (p - vec2(x, .30 + .30 * h1(n + 9.) + sin(t * .3 + n) * .012)) * vec2(dir, 1.) / (.026 + .016 * h1(n + 3.));
    q.y += sin(q.x * 2. - t * 5.) * .07 * smoothstep(.6, -1.2, q.x);
    float body = 1. - smoothstep(.85, 1.1, length(q * vec2(1., 2.7)));
    float tail = (1. - smoothstep(0., .14, abs(q.y) - (-q.x - .75) * .75)) * step(-1.55, q.x) * step(q.x, -.75);
    return max(body, tail);
  }
  // Fine silt, catching the light as it drifts.
  float silt(vec2 p, float scale, float sp) {
    vec2 q = p * scale + vec2(t * sp, -t * sp * .45 + sin(t * .2 + p.x * 5.) * .1), i = floor(q), f = fract(q) - .5;
    float r = h2(i); if (r < .72) return 0.;
    vec2 o = vec2(h2(i + 3.) - .5, h2(i + 8.) - .5) * .7;
    return (1. - smoothstep(.0, .05 + .06 * h2(i + 5.), length(f - o))) * (.35 + .65 * sin(t * (.4 + r) + r * 60.) * .5 + .3);
  }
  // Light bent by ripples: thin bright lines that crawl.
  float ripple(vec2 q) { float a = ns(q + t * .16), b = ns(q * 1.7 - t * .13 + 9.); return pow(max(0., 1. - abs(a - b) * 1.35), 9.); }

  // A scallop standing on the lake floor. Its front half lies against the back
  // half, and light escapes all round the edge. "lid" lowers the front half.
  vec3 shell(vec2 p, vec3 c, float on) {
    vec2 at = vec2(.5, .845); float breathe = .80 + .20 * sin(t * .8);
    vec3 gold = vec3(1., .72, .30);
    vec2 q = p - at; float a = atan(q.x, -q.y), d = length(q);
    float N = 14.5, spread = smoothstep(1.24, 1.12, abs(a));
    float edge = (.408 - .070 * a * a) * (1. + .020 * cos(a * N));
    float far = length((p - vec2(.5, .60)) * vec2(1., 1.1));
    // light spilling into the water
    c += on * gold * (exp(-far * 4.6) * .40 + lid * exp(-far * 2.2) * .75) * breathe;
    float rays = smoothstep(.42, .95, ns(vec2(a * 5.5 + 3., t * .08)) * .6 + ns(vec2(a * 14., 4. - t * .06)) * .5);
    c += on * gold * rays * smoothstep(1.35, .4, abs(a)) * exp(-max(d - edge, 0.) * 5.5) * (.42 + lid * .9) * breathe;
    // back half: seen as a bright rim when shut, and lit inside when open
    float back = (1. - smoothstep(edge * 1.045 - .004, edge * 1.045 + .004, d)) * spread;
    vec3 inside = mix(vec3(1., .93, .74), gold * vec3(.95, .80, .62), smoothstep(.10, .95, d / edge)) * (.80 + .20 * cos(a * N));
    c = mix(c, mix(vec3(1., .86, .52) * (.85 + .25 * breathe), inside, lid), back * on);
    float rim = exp(-abs(d - edge * 1.03) * 48.) * smoothstep(1.35, 1.1, abs(a));
    c += on * vec3(1., .78, .40) * rim * breathe * (.85 - .3 * lid);
    // what it keeps
    vec2 pq = (p - vec2(.5, .665)) / .062; float pr = length(pq);
    vec3 pearl = mix(vec3(1., .97, .90), vec3(.98, .80, .55), smoothstep(-.6, 1., pq.y + pq.x * .3));
    pearl += vec3(.5) * exp(-length(pq - vec2(-.35, -.4)) * 4.);
    c = mix(c, pearl, (1. - smoothstep(.93, 1.02, pr)) * smoothstep(.25, .6, lid) * on);
    c += on * lid * gold * exp(-max(pr - 1., 0.) * 1.6) * .35;
    // front half
    float fall = 1. - lid * .66; vec2 f = vec2(q.x * (1. - lid * .06), q.y / fall);
    float fa = atan(f.x, -f.y), fd = length(f), fe = (.399 - .0685 * fa * fa) * (1. + .022 * cos(fa * N)), u = fd / fe;
    float front = (1. - smoothstep(1. - .012, 1. + .012, u)) * smoothstep(1.22, 1.10, abs(fa));
    float rib = pow(cos(fa * N) * .5 + .5, .7), side = .5 + .5 * sin(fa * N + 1.1);
    float bands = .5 + .5 * sin(u * 38. + ns(vec2(fa * 6., u * 5.)) * 2.4);
    vec3 pale = vec3(.62, .60, .70), deep = vec3(.13, .15, .26), rose = vec3(.46, .34, .48);
    vec3 fr = mix(deep, mix(rose, pale, smoothstep(.35, .95, u)), (.16 + .84 * rib) * (.72 + .28 * side));
    fr *= (.62 + .46 * u) * (.84 + .16 * bands) * mix(1.05, .72, smoothstep(-.3, .3, f.x));
    fr += gold * pow(clamp(u, 0., 1.), 16.) * .75 * breathe * (1. - lid * .5);
    c = mix(c, fr, front * on);
    // the hinge: two small wings
    vec2 w = (p - vec2(.5, .842)) / vec2(.105, .030);
    c = mix(c, c * .35, on * .8 * exp(-pow((p.x - .5) / .17, 2.) - pow((p.y - .882) / .018, 2.)));   // it rests on the floor
    float wing = (1. - smoothstep(.9, 1.05, abs(w.x) + max(0., -w.y) * .25)) * (1. - smoothstep(.85, 1.1, abs(w.y)));
    c = mix(c, mix(deep, rose, .55 - w.y * .35) * .8, wing * on);
    float fl = smoothstep(.865, .90, p.y);
    c += on * gold * fl * exp(-pow((p.x - .5) / .24, 2.)) * exp(-(p.y - .87) * 13.) * (.16 + .5 * lid) * (.5 + fb(p * vec2(30., 60.))) * breathe;
    // sparks rising from it
    vec2 k = vec2(p.x * 11., p.y * 8. + t * .26), n = floor(k); float r = h2(n + 20.);
    float sp = step(.72 - lid * .2, r) * (1. - smoothstep(.02, .10, length(fract(k) - .5 - (vec2(h2(n), h2(n + 4.)) - .5) * .6)));
    c += on * gold * sp * smoothstep(.52, .38, p.y) * exp(-abs(p.x - .5) * 4.) * smoothstep(.02, .25, p.y);
    return c;
  }

  vec3 water(vec2 p) {
    float day = light.x, moon = light.y, dark = light.z, lock = light.w;
    vec3 topc = day * vec3(.13, .47, .50) + moon * vec3(.050, .130, .235) + dark * vec3(.034, .076, .124) + lock * vec3(.024, .056, .092);
    vec3 low  = day * vec3(.015, .10, .14) + moon * vec3(.006, .022, .052) + dark * vec3(.009, .021, .041) + lock * vec3(.006, .014, .028);
    vec3 beam = day * vec3(.62, .95, .86) + moon * vec3(.66, .80, 1.) + dark * vec3(.30, .42, .62) + lock * vec3(.35, .50, .72);
    float force = day * .85 + moon + dark * .40 + lock * .20;
    vec3 c = mix(topc, low, smoothstep(-.05, .95, p.y + (fb(p * 3. + t * .02) - .5) * .10));

    // the surface, from below
    vec2 src = vec2(.615, .215);
    float depth = max(p.y, .001), near = exp(-depth * 7.5);
    float rp = ripple(vec2((p.x - .5) * 5.5 / (.35 + depth * 2.4), 1.3 / (.10 + depth) ));
    c += beam * near * (.12 + rp * .85) * force * .50;

    // the moon, bent by the water above it
    vec2 bend = vec2(ns(vec2(p.y * 34., t * .55)) - .5, ns(vec2(p.x * 22. + 5., t * .45)) - .5) * vec2(.0085, .0055);
    float md = length((p + bend - src) * vec2(1., 1.12));
    float disc = 1. - smoothstep(.070, .079, md);
    c += vec3(.70, 1., .92) * exp(-length(p - vec2(.5, -.10)) * 3.0) * .42 * day;

    // stars, when there is no moon: small, and swimming a little
    vec2 sq = (p + bend * .5) * vec2(13., 16.), si = floor(sq); float sr = h2(si + 31.);
    float star = step(.70, sr) * (1. - smoothstep(.02, .15 + .13 * h2(si), length(fract(sq) - .5 - (vec2(h2(si + 1.), h2(si + 2.)) - .5) * .7)));
    c += vec3(.75, .85, 1.) * star * (.68 + .32 * sin(t * (.8 + sr * 2.) + sr * 90.)) * smoothstep(.56, .10, p.y) * (dark * .95 + lock * .22);

    // shafts of light
    vec2 from = mix(vec2(.5, -.45), src, moon); vec2 dv = p - from; float an = atan(dv.x, dv.y);
    float sh = ns(vec2(an * 9. + 2., t * .06)) * .6 + ns(vec2(an * 21., 3. + t * .05)) * .4;
    sh = smoothstep(.50, .86, sh) * smoothstep(1.05, .10, length(dv) * .92) * smoothstep(.06, .22, length(dv));
    c += beam * sh * force * mix(.26, .24, moon);
    float seas = smoothstep(.35, .62, fb((p + bend * .7 - src) * 17. + 4.6));
    c += vec3(.42, .58, .95) * (exp(-max(md - .074, 0.) * 15.) * .42 + exp(-md * 4.) * .16) * moon * (1. - disc);
    c = mix(c, mix(vec3(.72, .79, .90), vec3(.95, .97, .98), seas) * (1. - .10 * smoothstep(.02, .078, md)), disc * moon);

    // far away: fish and reeds, soft with distance
    float ff = max(max(fish(p, 1.), fish(p, 2.)), fish(p, 4.));
    c = mix(c, c * .42, ff * (day * .55 + moon * .85 + dark * .35) * (1. - lock));
    float floorY = .865 + (fb(vec2(p.x * 3.4, 2.)) - .5) * .10;
    float r1 = reeds(p, 3., 9., .66, .0075, .010, floorY + .02, .20);
    c = mix(c, mix(low * 1.5, topc * .55, .45), r1 * .72);
    // the floor
    float g = smoothstep(floorY - .012, floorY + .02, p.y);
    float grain = fb(p * vec2(26., 44.));
    vec3 bed = (low * 1.25 + topc * .16) * (.62 + .6 * grain);
    bed += beam * ripple(vec2(p.x * 9., (p.y - floorY) * 34.)) * force * .16 * smoothstep(1.02, .86, p.y);
    c = mix(c, bed, g);
    for (float i = 0.; i < 5.; i++) {                              // stones
      vec2 q = p - vec2(.10 + .20 * i + .07 * h1(i + 40.), .905 + .045 * h1(i + 50.)); float w = .040 + .045 * h1(i + 60.);
      q /= vec2(w, w * .52); float d = length(q) + (ns(q * 2. + i) - .5) * .22;
      vec3 st = mix(low * 1.1, topc * .55 + beam * force * .11, smoothstep(.55, -.95, q.y)) * (.8 + .35 * grain);
      c = mix(c, st, 1. - smoothstep(.92, 1.02, d));
    }
    if (lock > .001) c = shell(p, c, lock);
    // near: dark reeds at the sides, with the light on their edges
    float gap = mix(.56, .74, lock), r2 = reeds(p + vec2(.010, 0.), 17., 8., .84, .0125, .007, 1.06, gap), r3 = reeds(p, 17., 8., .84, .0125, .005, 1.06, gap);
    vec3 blade = low * .75 + vec3(.0, .012, .012) * (day + moon);
    c = mix(c, blade + beam * force * .16 * smoothstep(.95, .2, p.y) + lock * vec3(.16, .10, .03) * smoothstep(.2, .7, p.y), r3 * .96);
    c = mix(c, blade, r3 * r2 * .92);
    float mo = silt(p, 15., .09) * .55 + silt(p + 3.3, 9., .06) * .8;
    c += beam * mo * (day * .22 + moon * .32 + dark * .07 + lock * .05);
    return c * (1. - smoothstep(.42, .86, length(p - .5)) * .45);
  }`;
