// © 2026 Thevancorp-1801808400 · VBND30 · SPDX-License-Identifier: LicenseRef-Proprietary
// Cầu nối: cùng một index.html chạy được ở 2 chế độ.
//   - "server": có máy chủ Python (CHAY.bat / uvicorn) -> gọi /api/... như bình thường.
//   - "web":    không có máy chủ (GitHub Pages) -> chuyển /api/... sang Python chạy trong trình duyệt (Pyodide).
(() => {
  const goc = window.fetch.bind(window);
  let che = null, worker = null, sanSang = null, dem = 0;
  const cho = new Map();
  let resSan, rejSan, banner = null;

  function hienBanner(text, loi) {
    const dom = () => {
      if (!banner) {
        banner = document.createElement("div");
        banner.style.cssText = "position:fixed;left:0;right:0;top:0;z-index:99999;padding:10px 14px;font:14px system-ui,sans-serif;text-align:center;";
        document.body.appendChild(banner);
      }
      banner.style.background = loi ? "#fde8e8" : "#e8f0fe";
      banner.style.color = loi ? "#8a1c1c" : "#1a3c8a";
      banner.textContent = text;
    };
    document.body ? dom() : document.addEventListener("DOMContentLoaded", dom);
  }
  const anBanner = () => { if (banner) { banner.remove(); banner = null; } };

  async function themChanTrang() {
    if (document.getElementById("chu-ky")) return;
    try {
      const d = await (await window.fetch("/api/tac-gia")).json();
      const f = document.createElement("footer");
      f.id = "chu-ky";
      f.style.cssText = "text-align:center;padding:18px 12px 28px;font:13px system-ui,sans-serif;opacity:.7";
      f.textContent = `${d.ban_quyen} · ${d.chu_ky}`;
      document.body.appendChild(f);
    } catch (e) { /* không chặn ứng dụng */ }
  }

  function khoiDongWeb() {
    sanSang = new Promise((res, rej) => { resSan = res; rejSan = rej; });
    sanSang.catch(() => {});
    if (location.protocol === "file:") {
      const m = "Mở trực tiếp file index.html (file://) không chạy được phần xử lý. Hãy nhấp đúp CHAY.bat, hoặc dùng bản trên GitHub Pages.";
      hienBanner(m, true); rejSan(new Error(m)); return;
    }
    hienBanner("Đang tải Python…", false);
    try {
      worker = new Worker(new URL("static/pyodide_worker.js", document.baseURI));
    } catch (e) { hienBanner("Trình duyệt không tạo được Worker: " + e.message, true); rejSan(e); return; }
    worker.onerror = (e) => { const m = "Lỗi worker: " + (e.message || "không rõ"); hienBanner(m, true); rejSan(new Error(m)); };
    worker.onmessage = (ev) => {
      const m = ev.data;
      if (m.loai === "tien") hienBanner(m.text, false);
      else if (m.loai === "san") { anBanner(); resSan(); themChanTrang(); }
      else if (m.loai === "loi-khoi-dong") { hienBanner(m.text, true); rejSan(new Error(m.text)); }
      else if (m.loai === "kq") { const p = cho.get(m.id); cho.delete(m.id); if (p) p(m); }
    };
  }

  const xacDinh = (async () => {
    try {
      const r = await goc("api/tac-gia", { cache: "no-store" });
      che = r.ok && r.headers.get("X-Tac-Gia") ? "server" : "web";
    } catch (e) { che = "web"; }
    if (che === "web") khoiDongWeb();
    return che;
  })();

  async function layBytes(body) {
    if (body == null) return null;
    if (typeof body === "string") return new TextEncoder().encode(body).buffer;
    if (body instanceof ArrayBuffer) return body.slice(0);
    if (ArrayBuffer.isView(body)) return body.buffer.slice(body.byteOffset, body.byteOffset + body.byteLength);
    if (body instanceof Blob) return await body.arrayBuffer();
    throw new Error("Kiểu dữ liệu gửi đi chưa được hỗ trợ ở chế độ web.");
  }

  window.fetch = async function (input, init) {
    const url = typeof input === "string" ? input : (input && input.url) || String(input);
    if (!/^\/api\//.test(url)) return goc(input, init);
    await xacDinh;
    if (che === "server") return goc(input, init);
    await sanSang;
    const u = new URL(url, "http://localhost");
    const method = ((init && init.method) || "GET").toUpperCase();
    const body = await layBytes(init && init.body);
    const id = ++dem;
    const kq = await new Promise((res) => {
      cho.set(id, res);
      worker.postMessage({ id, method, path: u.pathname, q: Object.fromEntries(u.searchParams), body }, body ? [body] : []);
    });
    return new Response(kq.body, { status: kq.status, headers: kq.headers });
  };
})();
