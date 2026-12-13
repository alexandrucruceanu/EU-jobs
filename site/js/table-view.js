/**
 * table-view.js — Accessible Sortable Data Table + CSV/JSON Exporter (v3.0)
 * Follows Modern Web Guidance sortable-table patterns:
 * - Native <button type="button"> inside sortable <th scope="col">
 * - aria-sort="ascending|descending" on active <th> only
 * - Intl.Collator text sorting & raw data-value numeric sorting
 * - Reorders existing <tr> nodes without discarding focus/row state
 * - Single visually-hidden role="status" live region announcement
 */

import { escHtml, fmtNum, fmtPay, getWefTag, translateJobTitle, translateSector } from "./wef-data.js";

const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: "base" });

export function createTableView({ containerEl, onSelectJob, getDict, getRegion }) {
  let currentSortCol = 3; // default: Workers descending
  let currentSortDir = "descending";
  let lastFiltered = [];

  function wefRank(tag) {
    if (tag === "growth") return 3;
    if (tag === "volume") return 2;
    if (tag === "lost") return 1;
    return 0;
  }

  function render(filteredItems) {
    lastFiltered = filteredItems;
    const dict = getDict();
    const _t = (k, fb) => (dict && dict[k]) || fb || k;

    const cols = [
      { idx: 0, key: "table_col_isco", fb: "ISCO", type: "text" },
      { idx: 1, key: "table_col_occupation", fb: "Occupation", type: "text" },
      { idx: 2, key: "table_col_sector", fb: "Sector", type: "text" },
      { idx: 3, key: "table_col_jobs", fb: "Workers", type: "number" },
      { idx: 4, key: "table_col_pay", fb: "Median Pay", type: "number" },
      { idx: 5, key: "table_col_exposure", fb: "AI Exposure", type: "number" },
      { idx: 6, key: "table_col_outlook", fb: "Outlook", type: "number" },
      { idx: 7, key: "table_col_wef", fb: "WEF 2032", type: "number" }
    ];

    const theadCells = cols.map(c => {
      const sortAttr = c.idx === currentSortCol ? ` aria-sort="${currentSortDir}"` : "";
      return `<th scope="col" data-type="${c.type}" data-col-idx="${c.idx}"${sortAttr}>
        <button type="button" class="tbl-sort-btn" aria-description="${escHtml(_t("table_sort_hint", "Sortable"))}">
          <span>${escHtml(_t(c.key, c.fb))}</span>
          <span class="sort-arrow" aria-hidden="true"></span>
        </button>
      </th>`;
    }).join("");

    const sorted = [...filteredItems].sort((a, b) => {
      const f = currentSortDir === "ascending" ? 1 : -1;
      if (currentSortCol === 0) return f * collator.compare(String(a.code || ""), String(b.code || ""));
      if (currentSortCol === 1) return f * collator.compare(translateJobTitle(a.title, dict), translateJobTitle(b.title, dict));
      if (currentSortCol === 2) return f * collator.compare(translateSector(a.category, dict), translateSector(b.category, dict));
      if (currentSortCol === 3) return f * ((a.jobs || 0) - (b.jobs || 0));
      if (currentSortCol === 4) return f * ((a.pay || 0) - (b.pay || 0));
      if (currentSortCol === 5) return f * ((a.exposure ?? -1) - (b.exposure ?? -1));
      if (currentSortCol === 6) return f * ((a.outlook ?? -99) - (b.outlook ?? -99));
      return f * (wefRank(getWefTag(a.code)) - wefRank(getWefTag(b.code)));
    });

    const rowsHtml = sorted.map(d => {
      const title = translateJobTitle(d.title, dict);
      const sec = translateSector(d.category, dict);
      const exp = d.exposure != null ? d.exposure : null;
      const expCls = exp == null ? "" : exp >= 7 ? "exp-high" : exp >= 4 ? "exp-mid" : "exp-low";
      const out = d.outlook != null ? (d.outlook > 0 ? "+" : "") + d.outlook + "%" : "—";
      const outCol = d.outlook == null ? "var(--fg2)" : d.outlook > 0 ? "var(--green)" : d.outlook < 0 ? "var(--red)" : "var(--fg2)";
      const wef = getWefTag(d.code);
      const wefBadge = wef
        ? `<span class="wef-tbl-pill ${wef}">${escHtml(
            wef === "growth" ? _t("wef_badge_growth", "Fastest-Growing")
            : wef === "volume" ? _t("wef_badge_volume", "High Volume")
            : _t("wef_badge_lost", "High Displacement")
          )}</span>`
        : `<span style="color:var(--fg2);opacity:0.45;">—</span>`;

      return `<tr data-code="${escHtml(d.code || d.slug)}" tabindex="0">
        <td class="num-cell" data-value="${escHtml(d.code || "")}">${escHtml(d.code || "—")}</td>
        <td data-value="${escHtml(title)}"><button type="button" class="tbl-row-link">${escHtml(title)}</button></td>
        <td data-value="${escHtml(sec)}" style="color:var(--fg2);">${escHtml(sec)}</td>
        <td class="num-cell" data-value="${d.jobs || 0}">${fmtNum(d.jobs)}</td>
        <td class="num-cell" data-value="${d.pay || 0}">${fmtPay(d.pay)}</td>
        <td data-value="${exp ?? -1}"><span class="exp-pill ${expCls}">${exp != null ? exp + "/10" : "—"}</span></td>
        <td class="num-cell" data-value="${d.outlook ?? -99}" style="color:${outCol};">${out}</td>
        <td data-value="${wefRank(wef)}">${wefBadge}</td>
      </tr>`;
    }).join("");

    containerEl.innerHTML = `
      <div class="table-toolbar">
        <div class="table-count">
          <strong>${sorted.length}</strong> <span>${escHtml(_t("table_rows_shown", "occupations shown"))}</span>
        </div>
        <div class="table-actions">
          <button type="button" id="btnTableExportCsv" class="btn-action">
            <span aria-hidden="true">⬇</span> <span>${escHtml(_t("export_csv", "Export CSV"))}</span>
          </button>
          <button type="button" id="btnTableExportJson" class="btn-action">
            <span aria-hidden="true">{}</span> <span>${escHtml(_t("export_json", "Export JSON"))}</span>
          </button>
        </div>
      </div>
      <div id="tableSortStatus" role="status" class="visually-hidden"></div>
      <div class="table-scroll-region" role="region" aria-labelledby="occTableCaption" tabindex="0">
        <table class="occ-data-table" id="occDataTable">
          <caption id="occTableCaption" class="visually-hidden">${escHtml(_t("table_caption", "European occupations dataset"))}</caption>
          <thead><tr>${theadCells}</tr></thead>
          <tbody>${rowsHtml}</tbody>
        </table>
      </div>
    `;

    // Wire column sorting by reordering existing <tr> elements (Modern Web Guidance)
    const table = containerEl.querySelector("#occDataTable");
    const tbody = table.tBodies[0];
    const statusEl = containerEl.querySelector("#tableSortStatus");
    const byKey = new Map(filteredItems.map(d => [String(d.code || d.slug), d]));

    table.tHead.querySelectorAll(".tbl-sort-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        const th = btn.closest("th");
        const colIdx = parseInt(th.dataset.colIdx, 10);
        const type = th.dataset.type;
        const dir = (currentSortCol === colIdx && currentSortDir === "ascending") ? "descending" : "ascending";
        currentSortCol = colIdx;
        currentSortDir = dir;

        for (const hdr of table.tHead.rows[0].cells) hdr.removeAttribute("aria-sort");
        th.setAttribute("aria-sort", dir);

        const factor = dir === "ascending" ? 1 : -1;
        const rows = [...tbody.rows];
        const keyed = rows.map(r => {
          const cell = r.cells[colIdx];
          const raw = cell.dataset.value ?? cell.textContent.trim();
          return { r, val: type === "number" ? Number(raw) : raw };
        });
        keyed.sort((a, b) => factor * (type === "number" ? a.val - b.val : collator.compare(a.val, b.val)));
        for (const { r } of keyed) {
          if (typeof tbody.moveBefore === "function") tbody.moveBefore(r, null);
          else tbody.appendChild(r);
        }
        statusEl.textContent = `Sorted by ${btn.textContent.trim()}, ${dir}, ${rows.length} rows`;
      });
    });

    // Wire row clicks
    tbody.addEventListener("click", (e) => {
      const tr = e.target.closest("tr[data-code]");
      if (!tr) return;
      const item = byKey.get(tr.dataset.code);
      if (item && onSelectJob) onSelectJob(item);
    });
    tbody.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.tagName === "TR") {
        const item = byKey.get(e.target.dataset.code);
        if (item && onSelectJob) onSelectJob(item);
      }
    });

    containerEl.querySelector("#btnTableExportCsv").addEventListener("click", exportCsv);
    containerEl.querySelector("#btnTableExportJson").addEventListener("click", exportJson);
  }

  function exportCsv() {
    const dict = getDict();
    const region = getRegion();
    const header = ["ISCO_Code", "Occupation_EN", "Occupation_Localized", "Sector", "Workers", "Median_Pay_EUR", "AI_Exposure_0_10", "Growth_Outlook_Pct", "Education", "WEF_2032_Status", "ESCO_URL"];
    const csvCell = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
    const lines = [header.join(",")];
    lastFiltered.forEach(d => {
      lines.push([
        d.code || "",
        d.title || "",
        translateJobTitle(d.title, dict),
        translateSector(d.category, dict),
        d.jobs ?? "",
        d.pay ?? "",
        d.exposure ?? "",
        d.outlook ?? "",
        d.education || "",
        getWefTag(d.code) || "",
        d.url || ""
      ].map(csvCell).join(","));
    });
    const blob = new Blob(["\uFEFF" + lines.join("\n")], { type: "text/csv;charset=utf-8;" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `eu-jobs-${region}-filtered.csv`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1500);
  }

  function exportJson() {
    const region = getRegion();
    const blob = new Blob([JSON.stringify(lastFiltered, null, 2)], { type: "application/json;charset=utf-8;" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `eu-jobs-${region}-filtered.json`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1500);
  }

  return { render, exportCsv, exportJson };
}
