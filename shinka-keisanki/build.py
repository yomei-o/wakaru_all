# 「進化は計算機」シリーズの生成スクリプト
# src/*.html（本文断片）を共通テンプレートで包んで、このフォルダ直下に出力する。
# 断片の1行目は  <!--title: ... | ep: ... -->  の形式。
import re, pathlib
HERE = pathlib.Path(__file__).parent
HEAD = r'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<script>
  window.MathJax = {{ tex:{{inlineMath:[['\\(','\\)']],displayMath:[['$$','$$']]}}, svg:{{fontCache:'global'}} }};
</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js" id="MathJax-script"></script>
<style>
  :root{{
    --ink:#16211a; --ink-soft:#4a5a4f;
    --paper:#f1f6ef; --paper-edge:#d6e4d2;   /* 緑の紙：進化・集団 */
    --side:#2f5a3c; --side-bg:#e5efe2;
    --warn:#8a4b2f;
    --calc:#2a6a45; --calc-bg:#e5efe2;
    --rule:#cfe0ca; --hair:#a9c9a2;
    --acc:#2f8a55;
    --grid:#dbe9d6;
    --c1:#c0603a; --c2:#2f6fb0; --c3:#2f8a55; --c4:#8a5cb0;
  }}
  *{{box-sizing:border-box;}}
  html{{-webkit-text-size-adjust:100%;}}
  body{{margin:0;background:var(--paper-edge);color:var(--ink);
    font-family:"Hiragino Mincho ProN","Yu Mincho","YuMincho",'Noto Serif JP',serif;
    line-height:1.92;font-size:17px;letter-spacing:.01em;}}
  .sheet{{max-width:770px;margin:32px auto;background:var(--paper);
    padding:64px 70px 90px;box-shadow:0 1px 0 rgba(0,0,0,.04),0 20px 60px rgba(0,0,0,.10);
    border:1px solid var(--paper-edge);}}
  .sans,.series,.eyebrow,.byline,h2 .n,.aside,.caveat,.calc .tag,.fig .cap,.controls,.readout,.legend,table.dt,.keybox .lbl,.prob .lbl,details,.nav a,.foot,.hint,.btn{{
    font-family:"Hiragino Kaku Gothic ProN","Yu Gothic",'Noto Sans JP',sans-serif;}}
  .series{{font-size:12px;letter-spacing:.3em;color:var(--acc);margin:0 0 6px;font-weight:700;
    display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:6px;}}
  .series .ep{{color:var(--ink-soft);letter-spacing:.14em;font-weight:600;font-size:11.5px;}}
  .eyebrow{{font-size:12px;letter-spacing:.16em;color:var(--side);margin:0 0 22px;font-weight:600;}}
  h1{{font-size:34px;line-height:1.3;margin:0 0 8px;font-weight:600;letter-spacing:.02em;}}
  h1 .sub{{display:block;font-size:18px;color:var(--ink-soft);font-weight:400;margin-top:14px;letter-spacing:.05em;line-height:1.7;}}
  .byline{{font-size:12.5px;color:var(--ink-soft);letter-spacing:.06em;margin-top:26px;padding-top:18px;
    border-top:2px solid var(--ink);display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;}}
  h2{{font-size:23px;font-weight:600;margin:54px 0 4px;letter-spacing:.03em;line-height:1.42;}}
  h2 .n{{color:var(--acc);font-size:13.5px;letter-spacing:.12em;display:block;margin-bottom:3px;font-weight:600;}}
  h3{{font-size:17px;font-weight:600;margin:28px 0 2px;letter-spacing:.02em;}}
  p{{margin:15px 0;}}
  .lead{{font-size:19px;line-height:1.85;}}
  em{{font-style:normal;background:linear-gradient(transparent 62%, #c5e2bf 62%);padding:0 .05em;}}
  strong{{font-weight:600;}}
  .aside{{margin:24px 0;background:var(--side-bg);border-left:3px solid var(--side);padding:16px 22px;font-size:14.5px;line-height:1.8;color:#1f3a28;}}
  .aside .tag,.caveat .tag,.calc .tag{{display:block;font-size:11px;letter-spacing:.2em;font-weight:700;margin-bottom:7px;}}
  .aside .tag{{color:var(--side);}}
  .caveat{{margin:24px 0;background:#f6ede4;border-left:3px solid var(--warn);padding:16px 22px;font-size:14.5px;line-height:1.8;color:#3f2a1c;}}
  .caveat .tag{{color:var(--warn);}}
  .calc{{margin:26px 0;background:var(--calc-bg);border:1px solid #c9dfc3;border-left:3px solid var(--calc);padding:18px 24px 8px;border-radius:2px;}}
  .calc .tag{{color:var(--calc);}}
  .fig{{margin:26px 0;padding:18px 20px 20px;background:#f8fbf7;border:1px solid var(--rule);border-radius:4px;}}
  .fig .cap{{font-size:12.5px;color:var(--ink-soft);margin-bottom:10px;letter-spacing:.03em;}}
  .fig canvas{{width:100%;height:auto;display:block;background:#fff;border:1px solid var(--grid);border-radius:2px;touch-action:none;}}
  .controls{{display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin-top:14px;font-size:13px;color:var(--ink-soft);}}
  .controls label{{display:flex;flex-direction:column;gap:4px;min-width:220px;flex:1;}}
  .controls .val{{color:var(--acc);font-weight:700;}}
  input[type=range]{{width:100%;accent-color:var(--acc);}}
  .btn{{font-size:13px;color:var(--acc);background:#eef6eb;border:1px solid var(--rule);border-radius:3px;padding:8px 14px;cursor:pointer;font-weight:600;}}
  .btn:hover{{background:#e2efdd;}}
  .readout{{font-size:13.5px;margin-top:10px;padding:9px 13px;border-radius:3px;font-weight:600;line-height:1.6;background:#e5efe2;color:#245c3a;}}
  .legend{{display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:var(--ink-soft);margin-top:8px;}}
  .legend span{{display:inline-flex;align-items:center;gap:6px;}}
  .swatch{{width:12px;height:12px;border-radius:50%;display:inline-block;}}
  table.dt{{width:100%;border-collapse:collapse;margin:22px 0;font-size:13.5px;}}
  table.dt th,table.dt td{{border:1px solid var(--rule);padding:9px 12px;text-align:left;line-height:1.6;vertical-align:top;}}
  table.dt th{{background:var(--side-bg);color:var(--side);font-weight:700;letter-spacing:.04em;font-size:12.5px;}}
  table.dt td .g{{color:var(--acc);font-weight:700;}}
  .tw{{overflow-x:auto;}}
  mjx-container{{overflow-x:auto;overflow-y:hidden;max-width:100%;}}
  .divider{{text-align:center;color:var(--hair);letter-spacing:1em;margin:46px 0;font-size:12px;}}
  .keybox{{margin:30px 0;padding:20px 26px;border:1.5px solid var(--ink);background:#fcfefb;border-radius:2px;}}
  .keybox .lbl{{font-size:11px;letter-spacing:.2em;color:var(--ink-soft);font-weight:700;margin-bottom:4px;}}
  .prob{{margin:30px 0;padding:22px 26px 10px;border:1.5px dashed var(--acc);border-radius:2px;background:#eef6eb;}}
  .prob .lbl{{font-size:11px;letter-spacing:.2em;color:var(--acc);font-weight:700;margin-bottom:10px;}}
  .prob ol{{margin:0;padding-left:1.3em;}} .prob li{{margin:10px 0;}}
  details{{margin-top:12px;font-size:14px;}}
  summary{{cursor:pointer;color:var(--acc);font-weight:600;letter-spacing:.04em;}}
  details[open] summary{{margin-bottom:8px;}} .ans{{color:#1f4f33;line-height:1.75;}}
  .record{{margin:52px 0 8px;padding:30px 34px;border:1.5px solid var(--rule);border-radius:2px;background:linear-gradient(180deg,#fcfefb,#e8f1e5);}}
  .record h2{{margin-top:0;}} .record p:last-child{{margin-bottom:0;}}
  .nav{{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:24px 0 0;}}
  .nav a{{font-size:13px;color:var(--acc);text-decoration:none;padding:10px 16px;border:1px solid var(--rule);border-radius:3px;background:#eef6eb;font-weight:600;letter-spacing:.03em;}}
  .nav a:hover{{background:#e2efdd;}}
  .foot{{margin-top:56px;padding-top:20px;border-top:1px solid var(--rule);font-size:12px;color:var(--ink-soft);line-height:1.7;letter-spacing:.03em;}}
  .hint{{max-width:770px;margin:18px auto 0;font-size:12.5px;color:#5a6a5e;text-align:center;letter-spacing:.05em;}}
  .toc a{{color:var(--ink);text-decoration:none;display:block;padding:18px 22px;border:1px solid var(--rule);border-radius:3px;background:#fbfdfa;margin:14px 0;}}
  .toc a:hover{{background:#eef6eb;}}
  .toc .no{{font-size:12px;letter-spacing:.16em;color:var(--acc);font-weight:700;}}
  .toc .tt{{font-size:20px;font-weight:600;display:block;margin:2px 0 4px;}}
  .toc .ds{{font-size:14px;color:var(--ink-soft);line-height:1.75;display:block;}}
  .toc .hk{{font-size:12.5px;color:var(--side);font-weight:700;display:block;margin-top:6px;}}
  @media print{{
    @page{{size:A4;margin:18mm 16mm;}}
    body{{background:#fff;font-size:11pt;line-height:1.72;}}
    .sheet{{box-shadow:none;border:none;margin:0;max-width:none;padding:0;}}
    h1{{font-size:24pt;}} h1 .sub{{font-size:12.5pt;}}
    h2{{font-size:15pt;margin-top:24pt;break-after:avoid;}}
    .aside,.caveat,.calc,.keybox,.record,.prob,.fig,table.dt{{break-inside:avoid;}}
    .controls,details,.no-print,.nav{{display:none;}}
  }}
  @media (max-width:640px){{ .sheet{{padding:40px 16px 60px;margin:0;}} h1{{font-size:25px;}} body{{font-size:16px;}} .controls label{{min-width:100%;}} }}
</style>
</head>
<body>
<div class="sheet">
'''
TAIL = r'''
</div>
<p class="hint no-print">{hint}</p>
<script>
/* 共通：HiDPI canvas */
function setupHiDPI(c){{if(!c._w0){{c._w0=c.width;c._h0=c.height;}}var r=window.devicePixelRatio||1,w=c.clientWidth||c._w0,h=c._h0*w/c._w0;
  c.width=Math.round(w*r);c.height=Math.round(h*r);var x=c.getContext('2d');x.setTransform(r,0,0,r,0,0);return {{ctx:x,w:w,h:h}};}}
function randn(){{var u=1-Math.random(),v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}}
</script>
{script}
</body>
</html>
'''
def build():
    for src in sorted((HERE/'src').glob('*.html')):
        t = src.read_text(encoding='utf-8')
        m = re.match(r'<!--title:(.*?)\|hint:(.*?)-->\n', t, re.S)
        title, hint = m.group(1).strip(), m.group(2).strip()
        body = t[m.end():]
        parts = body.split('<!--SCRIPT-->')
        html = HEAD.format(title=title) + parts[0] + TAIL.format(hint=hint, script=parts[1] if len(parts) > 1 else '')
        (HERE/src.name).write_text(html, encoding='utf-8')
        print('built', src.name, len(html))
if __name__ == '__main__':
    build()
