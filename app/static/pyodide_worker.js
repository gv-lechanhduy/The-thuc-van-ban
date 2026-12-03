// © 2026 Thevancorp-1801808400 · VBND30 · SPDX-License-Identifier: LicenseRef-Proprietary
// Worker chạy Python (Pyodide) trong trình duyệt: nạp app/*.py rồi gọi api_core.xu_ly giống máy chủ FastAPI.
const PYODIDE_VERSION = "0.27.7";
const CDN = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;
const GOC = new URL("../", self.location.href).href;   // thư mục gốc của site
const BOOTSTRAP = `
import sys, json, os
sys.path.insert(0, os.getcwd())
from app import api_core
_st, _hd = 200, "{}"
def goi(method, path, q_json, body):
    global _st, _hd
    q = json.loads(q_json)
    b = body.to_py().tobytes() if body is not None else b""
    r = api_core.xu_ly(method, path, q, b)
    _st, _hd = r.status, json.dumps(r.headers)
    return r.body
def lay_tt():
    return _st, _hd
`;
const post = (o, tr) => self.postMessage(o, tr || []);
let py = null, goi = null, layTt = null;

async function khoiDong() {
  try {
    post({ loai: "tien", text: "Đang tải Python… (lần đầu 30–60 giây, các lần sau nhanh hơn)" });
    importScripts(CDN + "pyodide.js");
    py = await loadPyodide({ indexURL: CDN });

    post({ loai: "tien", text: "Đang tải thư viện xử lý văn bản…" });
    await py.loadPackage(["micropip", "lxml", "pillow", "pydantic", "pyyaml", "typing-extensions"]);
    const wheels = await (await fetch(GOC + "wheels/manifest.json")).json();
    py.globals.set("URLS", JSON.stringify(wheels.map((f) => GOC + "wheels/" + f)));
    await py.runPythonAsync("import micropip, json\nawait micropip.install(json.loads(URLS), deps=False)");

    post({ loai: "tien", text: "Đang nạp mã ứng dụng…" });
    const man = await (await fetch(GOC + "pyapp/manifest.json")).json();
    for (const f of man.files) {
      const dir = py.FS.cwd() + "/" + f.split("/").slice(0, -1).join("/");
      py.FS.mkdirTree(dir);
      const buf = new Uint8Array(await (await fetch(GOC + "pyapp/" + f)).arrayBuffer());
      py.FS.writeFile(py.FS.cwd() + "/" + f, buf);
    }
    await py.runPythonAsync(BOOTSTRAP);
    goi = py.globals.get("goi");
    layTt = py.globals.get("lay_tt");
    post({ loai: "san" });
  } catch (e) {
    post({ loai: "loi-khoi-dong", text: "Không khởi động được Python trên trình duyệt: " + (e && e.message ? e.message : e) });
    throw e;
  }
}

const san = khoiDong();
san.catch(() => {});

self.onmessage = async (ev) => {
  const { id, method, path, q, body } = ev.data;
  try {
    await san;
    const out = goi(method, path, JSON.stringify(q || {}), body ? new Uint8Array(body) : null);
    const [status, hd] = layTt().toJs();
    const bb = out.getBuffer();
    const data = bb.data.slice();          // sao chép ra khỏi bộ nhớ của Python
    bb.release(); out.destroy();
    post({ loai: "kq", id, status, headers: JSON.parse(hd), body: data.buffer }, [data.buffer]);
  } catch (e) {
    const msg = JSON.stringify({ detail: "Lỗi chạy trên trình duyệt: " + (e && e.message ? e.message : e) });
    const data = new TextEncoder().encode(msg);
    post({ loai: "kq", id, status: 500, headers: { "Content-Type": "application/json" }, body: data.buffer }, [data.buffer]);
  }
};
