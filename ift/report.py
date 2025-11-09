# ift/report.py
import base64
from io import BytesIO
from jinja2 import Template

HTML_TEMPLATE = """
<!doctype html>
<html>
<head><meta charset="utf-8"><title>IFT Report</title></head>
<body>
<h1>Image Forensic Report</h1>
<h2>{{ filename }}</h2>
<h3>Hashes</h3>
<ul>
  <li>MD5: {{ md5 }}</li>
  <li>SHA256: {{ sha256 }}</li>
  <li>pHash: {{ phash }}</li>
</ul>

<h3>EXIF / Metadata</h3>
<pre>{{ exif }}</pre>

<h3>LSB Check</h3>
<pre>{{ lsb }}</pre>

<h3>ELA Image</h3>
<img src="data:image/png;base64,{{ ela_b64 }}" alt="ELA"/>

</body>
</html>
"""

def pil_to_base64(img):
    buf = BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode('ascii')

def generate_html_report(out_path, info):
    t = Template(HTML_TEMPLATE)
    html = t.render(**info)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_path
