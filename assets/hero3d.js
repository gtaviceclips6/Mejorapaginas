/* Portada 3D de MejoraPaginas: un anillo de cristal y metal dibujado en vivo con WebGL (sin imágenes ni librerías).
   Gira despacio, sigue al dedo o al ratón y se para fuera de pantalla. Con movimiento reducido, un solo fotograma. */
(function () {
  var cv = document.getElementById('h3d'); if (!cv) return;
  var gl = cv.getContext('webgl', { antialias: false, alpha: true, premultipliedAlpha: false, powerPreference: 'high-performance' });
  if (!gl) { cv.closest('.h3').classList.add('no-gl'); return; }
  var VS = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
  var FS = [
    'precision highp float;',
    'uniform vec2 R;uniform float T;uniform vec2 M;uniform float S;',
    'mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}',
    // anillo retorcido de sección redondeada (como una cinta gruesa)
    'float sdBox2(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}',
    'float ring(vec3 p){',
    '  p.yz*=rot(0.55+M.y*0.35);p.xz*=rot(T*0.22+M.x*0.6);p.xy*=rot(0.35);',
    '  float a=atan(p.z,p.x);vec2 q=vec2(length(p.xz)-1.05,p.y);',
    '  q*=rot(a*1.5+T*0.35);',
    '  return sdBox2(q,vec2(0.34,0.085),0.06);',
    '}',
    'float ring2(vec3 p){',
    '  p.yz*=rot(-0.9+M.y*0.25);p.xy*=rot(T*-0.15+0.8);p.xz*=rot(M.x*0.4);',
    '  vec2 q=vec2(length(p.xz)-1.42,p.y);return length(q)-0.035;',
    '}',
    'float map(vec3 p){return min(ring(p),ring2(p));}',
    'vec3 nor(vec3 p){vec2 e=vec2(0.0015,0.);return normalize(vec3(map(p+e.xyy)-map(p-e.xyy),map(p+e.yxy)-map(p-e.yxy),map(p+e.yyx)-map(p-e.yyx)));}',
    // estudio: fondo oscuro con focos alargados (los reflejos que dan el aspecto de cristal)
    'vec3 env(vec3 d){',
    '  float y=d.y*0.5+0.5;vec3 c=mix(vec3(0.015,0.018,0.04),vec3(0.06,0.07,0.14),y);',
    '  float a=atan(d.x,d.z);',
    '  c+=vec3(1.0,0.98,1.0)*smoothstep(0.93,0.99,sin(a*3.0+0.6))*smoothstep(-0.2,0.5,d.y)*1.6;',
    '  c+=vec3(0.55,0.65,1.0)*smoothstep(0.96,1.0,sin(a*2.0-1.2))*1.4;',
    '  c+=vec3(0.28,0.33,1.0)*pow(max(0.,-d.y),3.)*0.8;',
    '  c+=vec3(1.)*smoothstep(0.985,1.,d.y)*2.;',
    '  return c;',
    '}',
    'void main(){',
    '  vec2 uv=(gl_FragCoord.xy-0.5*R)/min(R.x,R.y*1.0);',
    '  uv.x-=S*0.38;uv.y-=(1.-S)*0.62;',
    '  vec3 ro=vec3(0.,0.,5.6),rd=normalize(vec3(uv,-1.75));',
    '  float t=0.,d;bool hit=false;',
    '  for(int i=0;i<80;i++){d=map(ro+rd*t);if(d<0.0008){hit=true;break;}t+=d*0.9;if(t>9.)break;}',
    '  vec3 col=vec3(0.);float a=0.;',
    '  if(hit){',
    '    vec3 p=ro+rd*t,n=nor(p);',
    '    float fr=pow(1.-max(dot(n,-rd),0.),3.);',
    '    vec3 rf=reflect(rd,n);',
    '    vec3 tr=refract(rd,n,0.66);',
    '    vec3 refl=env(rf);',
    '    vec3 refr=vec3(env(refract(rd,n,0.64)).r,env(tr).g,env(refract(rd,n,0.68)).b);',
    '    col=mix(refr*vec3(0.75,0.82,1.05),refl,0.35+0.65*fr);',
    '    col+=vec3(0.16,0.22,0.9)*pow(max(dot(n,normalize(vec3(-0.6,-0.4,0.6))),0.),2.)*0.35;',
    '    a=1.;',
    '  }',
    '  col=col/(1.+col*0.35);col=pow(col,vec3(0.92));',
    '  gl_FragColor=vec4(col,a);',
    '}'
  ].join('\n');
  function sh(t, s) { var o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(o)); return null; } return o; }
  var v = sh(gl.VERTEX_SHADER, VS), f = sh(gl.FRAGMENT_SHADER, FS);
  if (!v || !f) { cv.closest('.h3').classList.add('no-gl'); return; }
  var pr = gl.createProgram(); gl.attachShader(pr, v); gl.attachShader(pr, f); gl.linkProgram(pr); gl.useProgram(pr);
  var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  var lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  var uR = gl.getUniformLocation(pr, 'R'), uT = gl.getUniformLocation(pr, 'T'), uM = gl.getUniformLocation(pr, 'M'), uS = gl.getUniformLocation(pr, 'S');
  gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var mx = 0, my = 0, tx = 0, ty = 0, vis = true, t0 = performance.now(), raf = 0, side = 0;
  function size() {
    var mob = innerWidth < 900, dpr = Math.min(devicePixelRatio || 1, mob ? 1.25 : 1.5);
    var w = cv.clientWidth, h = cv.clientHeight;
    cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    gl.viewport(0, 0, cv.width, cv.height); gl.uniform2f(uR, cv.width, cv.height);
    side = mob ? 0 : 1.0;
  }
  function draw(now) {
    raf = 0;
    mx += (tx - mx) * 0.05; my += (ty - my) * 0.05;
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform1f(uT, still ? 2.0 : (now - t0) / 1000); gl.uniform2f(uM, mx, my); gl.uniform1f(uS, side);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (!still && vis) raf = requestAnimationFrame(draw);
  }
  addEventListener('pointermove', function (e) { tx = (e.clientX / innerWidth - 0.5) * 2; ty = (e.clientY / innerHeight - 0.5) * 2; }, { passive: true });
  if (window.DeviceOrientationEvent && matchMedia('(pointer: coarse)').matches) addEventListener('deviceorientation', function (e) { if (e.gamma == null) return; tx = Math.max(-1, Math.min(1, e.gamma / 30)); ty = Math.max(-1, Math.min(1, (e.beta - 45) / 40)); }, { passive: true });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; if (vis && !raf) raf = requestAnimationFrame(draw); }).observe(cv);
  addEventListener('resize', function () { size(); if (still || !raf) draw(performance.now()); });
  size(); draw(performance.now());
  cv.closest('.h3').classList.add('gl-on');
})();
