/**
 * canvas-views.js — HTML5 Canvas 2D Treemap & 2D Scatter Matrix Engine (v3.0)
 */

import { tileColorCSS, tileSubInfo } from "./colors.js";
import { fmtNum, translateJobTitle, translateSector } from "./wef-data.js";

const MARGIN = 12;
const GAP = 1.5;
const CAT_PAD = 3;

function worstAspect(row, rowSum, side, totalArea, availableExtent) {
  const rowExtent = availableExtent * (rowSum / totalArea);
  if (rowExtent === 0) return Infinity;
  let worst = 0;
  for (const item of row) {
    const itemLen = side * (item.value / rowSum);
    if (itemLen === 0) continue;
    const aspect = Math.max(rowExtent / itemLen, itemLen / rowExtent);
    if (aspect > worst) worst = aspect;
  }
  return worst;
}

export function squarify(items, x, y, w, h) {
  if (items.length === 0) return [];
  if (items.length === 1) return [{ ...items[0], rx: x, ry: y, rw: w, rh: h }];
  const total = items.reduce((s, d) => s + d.value, 0);
  if (total === 0) return [];
  const results = [];
  let remaining = [...items], cx = x, cy = y, cw = w, ch = h;
  while (remaining.length > 0) {
    const remTotal = remaining.reduce((s, d) => s + d.value, 0);
    const vertical = cw >= ch;
    const side = vertical ? ch : cw;
    let row = [remaining[0]], rowSum = remaining[0].value;
    for (let i = 1; i < remaining.length; i++) {
      const candidate = [...row, remaining[i]];
      const candidateSum = rowSum + remaining[i].value;
      if (worstAspect(candidate, candidateSum, side, remTotal, vertical ? cw : ch) <
          worstAspect(row, rowSum, side, remTotal, vertical ? cw : ch)) {
        row = candidate;
        rowSum = candidateSum;
      } else break;
    }
    const rowFraction = rowSum / remTotal;
    const rowThickness = vertical ? cw * rowFraction : ch * rowFraction;
    let offset = 0;
    for (const item of row) {
      const itemFraction = item.value / rowSum;
      const itemLength = side * itemFraction;
      if (vertical) results.push({ ...item, rx: cx, ry: cy + offset, rw: rowThickness, rh: itemLength });
      else results.push({ ...item, rx: cx + offset, ry: cy, rw: itemLength, rh: rowThickness });
      offset += itemLength;
    }
    if (vertical) { cx += rowThickness; cw -= rowThickness; }
    else { cy += rowThickness; ch -= rowThickness; }
    remaining = remaining.slice(row.length);
  }
  return results;
}

export function computeLayout(data, view, containerWidth, isMobile) {
  let rects = [];
  let groupRects = [];
  let scatterNodes = [];
  let height = 640;

  if (view === "treemap") {
    const tx = MARGIN, ty = MARGIN, tw = Math.max(280, containerWidth - MARGIN * 2);
    const byCategory = {};
    for (const d of data) {
      if (!byCategory[d.category]) byCategory[d.category] = [];
      byCategory[d.category].push(d);
    }
    const categories = Object.keys(byCategory).map(cat => ({
      cat,
      items: byCategory[cat].sort((a, b) => (b.jobs || 0) - (a.jobs || 0)),
      value: byCategory[cat].reduce((s, d) => s + (d.jobs || 1), 0)
    })).sort((a, b) => b.value - a.value);

    const totalValue = categories.reduce((s, c) => s + c.value, 0);

    if (isMobile) {
      let currentY = ty;
      const minCatH = 155;
      const baseH = Math.max(1200, categories.length * minCatH);
      for (const c of categories) {
        const catH = Math.max(minCatH, (c.value / (totalValue || 1)) * baseH);
        groupRects.push({ ...c, rx: tx, ry: currentY, rw: tw, rh: catH });
        currentY += catH + GAP * 2;
      }
      height = Math.round(currentY + MARGIN);
    } else {
      height = Math.round(Math.max(580, Math.min(960, containerWidth * 0.66)));
      const th = height - MARGIN * 2;
      groupRects = squarify(categories, tx, ty, tw, th);
    }

    for (const g of groupRects) {
      const inner = squarify(
        g.items.map(d => ({ ...d, value: d.jobs || 1 })),
        g.rx + CAT_PAD, g.ry + CAT_PAD,
        Math.max(1, g.rw - CAT_PAD * 2), Math.max(1, g.rh - CAT_PAD * 2)
      );
      inner.forEach((r, idx) => rects.push({ ...r, isLargestInCat: idx === 0 }));
    }
  } else if (view === "matrix") {
    height = isMobile ? 540 : Math.max(580, Math.round(containerWidth * 0.52));
    const padL = 72, padR = 28, padT = 32, padB = 52;
    const plotW = Math.max(200, containerWidth - padL - padR);
    const plotH = Math.max(200, height - padT - padB);

    const pays = data.filter(d => d.pay != null).map(d => d.pay);
    const minP = pays.length ? Math.min(...pays) * 0.9 : 15000;
    const maxP = pays.length ? Math.max(...pays) * 1.08 : 140000;
    const maxJobs = Math.max(...data.map(d => d.jobs || 1), 1);

    scatterNodes = data.map(d => {
      const exp = d.exposure != null ? d.exposure : 5;
      const pay = d.pay != null ? d.pay : (minP + maxP) / 2;
      const jitter = ((parseInt(String(d.code || "0"), 10) % 19) - 9) * 0.035;
      const nx = Math.max(0, Math.min(10, exp + jitter)) / 10;
      const ny = (Math.log(Math.max(minP, pay)) - Math.log(minP)) / (Math.log(maxP) - Math.log(minP) || 1);
      const sx = padL + nx * plotW;
      const sy = padT + (1 - Math.max(0, Math.min(1, ny))) * plotH;
      const sr = Math.max(4, Math.min(26, Math.sqrt((d.jobs || 1) / maxJobs) * 26));
      return { ...d, sx, sy, sr, padL, padR, padT, padB, minP, maxP };
    });
  }

  return { rects, groupRects, scatterNodes, height };
}

export function drawCanvasScene(ctx, state) {
  const {
    view, width, height, isLight, rects, groupRects, scatterNodes,
    hovered, colorMode, payMin, payMax, hasActiveFilters, isItemMatching, dict
  } = state;
  const _t = (k, fb) => (dict && dict[k]) || fb || k;

  ctx.fillStyle = isLight ? "#f1f5f9" : "#0a0a0f";
  ctx.fillRect(0, 0, width, height);

  if (view === "treemap") {
    for (const r of rects) {
      const isHov = r === hovered;
      const isMatch = isItemMatching(r);
      const g = GAP / 2, rx = r.rx + g, ry = r.ry + g, rw = r.rw - g * 2, rh = r.rh - g * 2;
      if (rw <= 0 || rh <= 0) continue;

      const baseAlpha = isHov ? 0.92 : 0.65;
      const alpha = isMatch ? baseAlpha : baseAlpha * 0.12;
      ctx.fillStyle = tileColorCSS(r, colorMode, alpha, payMin, payMax);
      ctx.fillRect(rx, ry, rw, rh);

      if (isHov || (isMatch && hasActiveFilters)) {
        ctx.strokeStyle = isHov ? (isLight ? "#000" : "#fff") : (isLight ? "rgba(0,0,0,0.45)" : "rgba(255,255,255,0.45)");
        ctx.lineWidth = isHov ? 2.5 : 1;
        ctx.strokeRect(rx, ry, rw, rh);
      }

      if ((rw > 48 && rh > 18) || (r.isLargestInCat && rw > 30 && rh > 14)) {
        ctx.save();
        ctx.beginPath();
        ctx.rect(rx + 4, ry + 2, rw - 8, rh - 4);
        ctx.clip();
        const fontSize = Math.min(13, Math.max(9, Math.min(rw / 10, rh / 3)));
        ctx.font = `500 ${fontSize}px -apple-system, system-ui, sans-serif`;
        const textAlpha = isMatch ? 0.92 : 0.2;
        ctx.fillStyle = isHov
          ? (isLight ? "#000" : "#fff")
          : (isLight ? `rgba(15,23,42,${textAlpha})` : `rgba(255,255,255,${textAlpha})`);
        ctx.textBaseline = "top";
        ctx.fillText(translateJobTitle(r.title, dict), rx + 5, ry + 4);
        if (rh > 30 && rw > 50) {
          ctx.font = `400 ${Math.max(8, fontSize - 2)}px -apple-system, system-ui, sans-serif`;
          ctx.fillStyle = isLight ? `rgba(15,23,42,${textAlpha * 0.65})` : `rgba(255,255,255,${textAlpha * 0.65})`;
          ctx.fillText(tileSubInfo(r, colorMode, fmtNum), rx + 5, ry + 4 + fontSize + 2);
        }
        ctx.restore();
      }
    }

    for (const gr of groupRects) {
      ctx.strokeStyle = isLight ? "rgba(0,0,0,0.16)" : "rgba(255,255,255,0.18)";
      ctx.lineWidth = 1.5;
      ctx.strokeRect(gr.rx + 0.5, gr.ry + 0.5, gr.rw - 1, gr.rh - 1);
      if (gr.rw > 40 && gr.rh > 16) {
        const label = translateSector(gr.cat, dict);
        const fs = Math.min(14, Math.max(9, Math.min(gr.rw / 12, gr.rh / 5)));
        ctx.font = `700 ${fs}px -apple-system, system-ui, sans-serif`;
        ctx.textBaseline = "bottom";
        ctx.fillStyle = isLight ? "rgba(0,0,0,0.35)" : "rgba(255,255,255,0.35)";
        const m = ctx.measureText(label);
        ctx.fillText(label, gr.rx + gr.rw - m.width - 6, gr.ry + gr.rh - 4);
      }
    }
    return;
  }

  // Scatter Matrix View
  if (!scatterNodes.length) return;
  const { padL, padR, padT, padB, minP, maxP } = scatterNodes[0];
  const plotW = width - padL - padR;
  const plotH = height - padT - padB;
  const midX = padL + plotW / 2;
  const midY = padT + plotH / 2;

  ctx.fillStyle = isLight ? "rgba(239,68,68,0.06)" : "rgba(239,68,68,0.08)";
  ctx.fillRect(midX, padT, plotW / 2, plotH / 2);
  ctx.fillStyle = isLight ? "rgba(16,185,129,0.06)" : "rgba(16,185,129,0.08)";
  ctx.fillRect(padL, padT, plotW / 2, plotH / 2);
  ctx.fillStyle = isLight ? "rgba(59,130,246,0.04)" : "rgba(59,130,246,0.05)";
  ctx.fillRect(padL, midY, plotW / 2, plotH / 2);
  ctx.fillStyle = isLight ? "rgba(245,158,11,0.06)" : "rgba(245,158,11,0.08)";
  ctx.fillRect(midX, midY, plotW / 2, plotH / 2);

  ctx.font = "600 12px -apple-system, system-ui, sans-serif";
  ctx.fillStyle = isLight ? "rgba(15,23,42,0.38)" : "rgba(255,255,255,0.32)";
  ctx.textAlign = "right"; ctx.textBaseline = "top";
  ctx.fillText(_t("quadrant_q1", "High Pay · High Exposure"), width - padR - 10, padT + 10);
  ctx.textAlign = "left";
  ctx.fillText(_t("quadrant_q2", "High Pay · Low Exposure"), padL + 10, padT + 10);
  ctx.textBaseline = "bottom";
  ctx.fillText(_t("quadrant_q3", "Low Pay · Low Exposure"), padL + 10, height - padB - 10);
  ctx.textAlign = "right";
  ctx.fillText(_t("quadrant_q4", "Low Pay · High Exposure"), width - padR - 10, height - padB - 10);

  // Grid & axes
  ctx.strokeStyle = isLight ? "rgba(0,0,0,0.08)" : "rgba(255,255,255,0.08)";
  ctx.lineWidth = 1;
  ctx.font = "500 11px -apple-system, system-ui, sans-serif";
  ctx.fillStyle = isLight ? "#475569" : "#888894";
  ctx.textAlign = "center"; ctx.textBaseline = "top";
  for (let i = 0; i <= 10; i += 2) {
    const x = padL + (i / 10) * plotW;
    ctx.beginPath(); ctx.moveTo(x, padT); ctx.lineTo(x, height - padB); ctx.stroke();
    ctx.fillText(String(i), x, height - padB + 8);
  }
  ctx.fillText(_t("tt_exposure", "Digital AI Exposure") + " (0–10)", padL + plotW / 2, height - 20);

  ctx.textAlign = "right"; ctx.textBaseline = "middle";
  [20000, 35000, 50000, 75000, 100000].forEach(p => {
    if (p < minP || p > maxP) return;
    const ny = (Math.log(p) - Math.log(minP)) / (Math.log(maxP) - Math.log(minP) || 1);
    const y = padT + (1 - ny) * plotH;
    ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(width - padR, y); ctx.stroke();
    ctx.fillText("€" + Math.round(p / 1000) + "K", padL - 8, y);
  });

  // Bubbles
  for (const n of scatterNodes) {
    const isHov = n === hovered;
    const isMatch = isItemMatching(n);
    const alpha = isHov ? 0.95 : (isMatch ? 0.72 : 0.08);
    ctx.beginPath();
    ctx.arc(n.sx, n.sy, isHov ? n.sr + 2.5 : n.sr, 0, Math.PI * 2);
    ctx.fillStyle = tileColorCSS(n, colorMode, alpha, payMin, payMax);
    ctx.fill();
    if (isHov || (isMatch && hasActiveFilters)) {
      ctx.strokeStyle = isHov ? (isLight ? "#000" : "#fff") : "rgba(255,255,255,0.5)";
      ctx.lineWidth = isHov ? 2 : 1;
      ctx.stroke();
    }
  }
  ctx.textAlign = "left";
}
