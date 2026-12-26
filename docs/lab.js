(() => {
  "use strict";
  const $ = s => document.querySelector(s);
  const $$ = s => [...document.querySelectorAll(s)];
  const {range, joint, rank, geometry, fraction} = window.Forge;
  const repo = "https://github.com/Smart-turtle/MathForge-ATG";
  const query = new URLSearchParams(location.search);
  let zh = query.has("lang") ? query.get("lang") === "zh" : /^zh/i.test(navigator.language);
  const tr = (en, cn) => zh ? cn : en;
  const lang = () => tr("en","zh");
  const icon = (name, cls="") => `<svg aria-hidden="true" class="icon ${cls}"><use href="#${name}"/></svg>`;
  const escape = t => String(t).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
  const number = n => Number(n.toFixed(3)).toString();
  const words = $$("[data-zh]").map(el => [el, el.textContent]);
  let tab = ["cuts","rank","geometry"].includes(query.get("lab")) ? query.get("lab") : "cuts";
  const defaults = () => ({
    cuts:{r:6,d:5,e:0,order:"ABCD",cut:0},
    geometry:{points:[[1,1],[9,1],[1,7],[3,3]],bits:2,active:3},
    rank:{r:64,h:4,e:10}
  });
  const state = defaults();
  let last, noticeTimer;
  // Accept only supported finite states. Untrusted query text never enters HTML.
  const limits = {cuts:{r:[2,16],d:[1,16],e:[0,95],cut:[0,2]},
      rank:{r:[4,100],e:[0,95]}, geometry:{bits:[0,8],active:[0,3]}};
  for (const [key,[lo,hi]] of Object.entries(limits[tab])) {
    const raw = query.get(key);
    if (raw && /^\d{1,3}$/.test(raw) && +raw>=lo && +raw<=hi) state[tab][key] = +raw;
  }
  if (tab==="rank" && ["1","2","4","8"].includes(query.get("h"))) state.rank.h = +query.get("h");
  if (tab==="cuts" && query.get("order")==="BADC") state.cuts.order="BADC";
  const ps = query.get("points");
  if (tab==="geometry" && ps && /^\d{1,2},\d(?:,\d{1,2},\d){3}$/.test(ps)) {
    const xy = ps.split(",").map(Number);
    const pts = range(4).map(i=>xy.slice(2*i,2*i+2));
    if (new Set(pts.map(String)).size===4 && pts.every(([x,y])=>x>=1&&x<=13&&y>=1&&y<=7)) {
      state.geometry.points=pts;
    }
  }

  function notify(t) {
    clearTimeout(noticeTimer);
    $("#notice").textContent = t;
    $("#notice").hidden = false;
    noticeTimer = setTimeout(() => { $("#notice").hidden = true; }, 2100);
  }
  async function copy(t) {
    try {
      await navigator.clipboard.writeText(t);
      notify(tr("Copied to clipboard","已复制到剪贴板"));
    } catch {
      const dlg = $("#copyFallback");
      dlg.querySelector("textarea").value = t;
      dlg.showModal();
      dlg.querySelector("textarea").select();
    }
  }
  function urlForLab() {
    const link = new URL(location.protocol==="file:" ? "https://smart-turtle.github.io/MathForge-ATG/" : location.href);
    link.hash=""; link.search="";
    const std = defaults()[tab];
    for (const [k,v] of Object.entries(state[tab])) {
      if (String(v)!==String(std[k])) link.searchParams.set(k,String(v));
    }
    link.searchParams.set("lang",lang());
    link.searchParams.set("lab",tab);
    return link;
  }
  function setLink() {
    const link = urlForLab();
    link.hash=location.hash;
    try { history.replaceState({}, "", link); } catch { /* file preview */ }
  }
  function limitButtons() {
    $("#labs").setAttribute("aria-label",tr("Choose a lab","切换实验"));
    $("#resetLab").setAttribute("aria-label",tr("Reset experiment","重置实验"));
    $("#copyInstall").setAttribute("aria-label",tr("Copy installation command","复制安装命令"));
    $("#jump").setAttribute("aria-label",tr("Jump to question","选择题目"));
    $("#restart").setAttribute("aria-label",tr("Start over","重新开始"));
    $("#guide").href = repo + tr("#quick-start","/blob/main/README.zh-CN.md");
    $("#language span").textContent = tr("中文","English");
    document.documentElement.lang = tr("en","zh-CN");
    document.title = tr("MathForge · Arithmetic Tensor Geometry Lab","MathForge · 算术张量几何实验室");
    words.forEach(([el,en]) => { el.textContent = tr(en, el.dataset.zh); });
  }
  const slider = (key, label, min, max, step=1) => `
    <div class="slider"><label for="p-${key}">${label}</label><output id="o-${key}" for="p-${key}"></output>
    <input id="p-${key}" data-param="${key}" min="${min}" max="${max}" step="${step}" type="range"></div>`;
  const pills = (key, label, pairs) => `
    <div class="pills"><span>${label}</span><div role="group" aria-label="${label}">${pairs.map(([v,t]) =>
      `<button data-value="${v}" data-param="${key}">${t}</button>`).join("")}</div></div>`;
  const labelError = () => tr("Relative error ε","相对误差 ε");
  function controls() {
    const r = tr("Identity size r","单位阵阶数 r");
    let html;
    if (tab === "cuts") {
      html = slider("r",tr("Target size r","目标维数 r"),2,16)
           + slider("d",tr("Branch width d","分支维数 d"),1,16)
           + slider("e",labelError(),0,95);
    } else if (tab === "geometry") {
      html = slider("bits",tr("Label size d","标签维数 d"),0,8)
           + pills("active",tr("Move point","移动点"),[..."ABCD"].map((a,i) => [i,a]))
           + `<div class="nudges"><span id="coords"></span><div>${[["←",-1,0,"Left","向左"],["↑",0,1,"Up","向上"],["↓",0,-1,"Down","向下"],["→",1,0,"Right","向右"]].map(([g,x,y,en,cn]) =>
             `<button aria-label="${tr(en,cn)}" data-dx="${x}" data-dy="${y}">${g}</button>`).join("")}</div></div>`;
    } else {
      html = slider("r",r,4,100)
           + slider("e",labelError(),0,95)
           + pills("h",tr("Denominator h","分母 h"),[1,2,4,8].map(x => [x,x]));
    }
    $("#params").innerHTML = html;
  }
  function refreshControls() {
    const s = state[tab];
    $$("#params input").forEach(el => {
      const k = el.dataset.param, value = s[k];
      el.value = value;
      const pct = 100*(value - Number(el.min))/(Number(el.max)-Number(el.min));
      el.style.setProperty("--at", pct+"%");
      const text = k === "e" ? value+"%" : k === "bits" ? String(2**value) : String(value);
      $("#o-"+k).textContent = text;
      el.setAttribute("aria-valuetext",text);
    });
    $$("#params button[data-value]").forEach(el => el.setAttribute("aria-pressed",
      String(s[el.dataset.param] === Number(el.dataset.value))));
    if (tab === "geometry") {
      const [x,y] = s.points[s.active];
      $("#coords").textContent = "ABCD"[s.active] + "  ("+x+", "+y+")";
      $$("[data-dx]").forEach(el => {
        el.disabled = !canMove(s.active, x+Number(el.dataset.dx), y+Number(el.dataset.dy));
      });
    }
  }
  function verdict(name, status, mood, value, body) {
    $("#summary").innerHTML = `<div class="verdict"><span>${name}</span><b class="badge ${mood}">${status}</b></div>
      <div class="equation">${value}</div><p>${body}</p>`;
  }
  function header(a, b, desc) {
    $("#title").innerHTML = a + ` <em>${b}</em>`;
    $("#subtitle").textContent = desc;
  }
  const colors = ["#6345e8","#de6529"];
  const defs = `<defs>
    <linearGradient id="bluepaint" x1="0" y1=".8" x2="1" y2=".3">
      <stop stop-color="#7056fb" stop-opacity=".10"/><stop offset="1" stop-color="#7455fd" stop-opacity=".38"/>
    </linearGradient>
    <linearGradient id="orangepaint" x1="0" y1=".8" x2="1" y2=".1">
      <stop stop-color="#ff8b3a" stop-opacity=".46"/><stop offset="1" stop-color="#ffa65b" stop-opacity=".12"/>
    </linearGradient>
    <filter id="drop" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#412590" flood-opacity=".15"/>
    </filter></defs>`;
  function poly(vertices, index, n) {
    const c = colors[index];
    const mix = (a,b,t) => a.map((x,i) => x+(b[i]-x)*t);
    let lines = "";
    if (vertices.length === 3) {
      vertices.forEach((p,i) => {
        const a = vertices[(i+1)%3], b = vertices[(i+2)%3];
        for (let k = 1; k < n; k++) {
          lines += "M"+mix(p,a,k/n).join(",")+"L"+mix(p,b,k/n).join(",");
        }
      });
    }
    return `<polygon points="${vertices.map(v=>v.join(",")).join(" ")}" fill="url(#${index?"orange":"blue"}paint)"
                 stroke="${c}" stroke-linejoin="round" stroke-width="2.4"/>
            <path d="${lines}" fill="none" stroke="${c}" opacity=".29" stroke-width="1"/>`;
  }
  function site(letter, [x,y], c, active=false, moving=false) {
    return `<g transform="translate(${x} ${y})" ${moving?'data-point="'+letter+'"':''}>
      <circle r="29" fill="${c}" opacity="${active?".19":".08"}"/>
      <circle r="21" fill="white" stroke="${c}" stroke-width="2.4" filter="url(#drop)"/>
      <text text-anchor="middle" y="7" font-weight="700" fill="${c}" font-size="20">${letter}</text></g>`;
  }
  function cutsView(s) {
    const {r,d,order,cut,e} = s;
    const out = joint(r,d,e,order);
    const {rows,minima,sides,required,checks,passed,excluded,ratio,threshold,score,gamma} = out;
    const single = passed < 7, bad = single || excluded;
    const normal = order === "ABCD";
    const cutName = i => sides[i] + " | " + order.slice(i+1);
    const labels = ["ABC","BCD"];
    const names = labels.map((x,j)=>`<span class="branch b${j}"><i></i>${x}</span>`);
    if (single) header(tr("One cut","一个割"),tr("is enough.","就够了。"),tr("A single rank deficit already rules out the requested approximation.","仅凭一个割的秩不足，就能排除要求的近似。"));
    else if (excluded) header(tr("Every cut passes.","单割全通过，"),tr("The network fails.","网络却无解。"),
      tr("Two branches pass all seven rank tests. Can the same branches satisfy every cut together?","两个分支通过了全部七个单割秩检验。它们能同时满足所有割的要求吗？"));
    else header(tr("The test passes.","通过了检验，"),tr("Can you build it?","能构造出来吗？"),
      tr("A passing bound leaves a question open. Try a different site order or change the error budget.","通过必要条件仍需给出构造。试试调整位置顺序或误差预算。"));
    const coords = [[86,166],[277,57],[443,271],[634,162]];
    const points = Object.fromEntries([...order].map((x,i)=>[x,coords[i]]));
    const x = (coords[cut][0]+coords[cut+1][0])/2;
    const polyset = labels.map((name,j)=>poly([...name].map(a=>points[a]),j,Math.min(9, d+1))).join("");
    const svgLabel = tr("Sites in order ","位置顺序 ")+order+tr(". Cut ","，割 ")+cutName(cut)+tr(". Rank caps ","。秩上限 ")+rows.map(row=>row[cut]).join(", ");
    const swaps = tr("Switch between ABCD and BADC","切换 ABCD 与 BADC");
    $("#stage").innerHTML = `
      <div class="overline">
        <button class="order" data-swap title="${swaps}" aria-label="${swaps}">${tr("Order","顺序")} <b>${order}</b> ⇄</button>
        <div class="stepper"><button aria-label="${tr("Previous cut","上一割")}" data-step="-1">${icon("chev","mirror")}</button>
        <span>${tr("Cut","割")} ${cut+1} / 3</span><button aria-label="${tr("Next cut","下一割")}" data-step="1">${icon("chev")}</button></div>
      </div>
      <svg class="picture" role="img" aria-label="${svgLabel}" viewBox="0 0 720 330">
        ${defs}
        <path d="M${x-19} 30v271h38V30z" fill="#5246b8" opacity=".042"/>
        ${polyset}
        <path d="M${x} 29V306" fill="none" stroke="#292545" stroke-width="2" stroke-dasharray="6 6"/>
        <g transform="translate(${x} 21)"><rect x="-51" y="-15" width="102" height="30" rx="8" fill="#292545"/>
        <text font-size="15" y="5" text-anchor="middle" fill="white" font-weight="600">${cutName(cut)}</text></g>
        ${[...order].map(a=>site(a,points[a],a==="A"?colors[0]:a==="D"?colors[1]:"#292545")).join("")}
        ${[0,1].map(j=>{
          const pos = normal ? [[188,264],[531,68]] : [[104,69],[618,259]];
          return `<g transform="translate(${pos[j].join(" ")})">
            <rect x="-52" y="-18" width="104" height="36" rx="18" fill="white" stroke="${colors[j]}" stroke-opacity=".32"/>
            <circle cx="-33" r="5" fill="${colors[j]}"/><text fill="${colors[j]}" text-anchor="middle" x="6" y="6" font-weight="700" font-size="17">${labels[j]} · ${rows[j][cut]}</text>
          </g>`;
        }).join("")}
      </svg>`;
    $("#data").innerHTML = `<table class="profiles">
      <thead><tr><th>${tr("Branch","分支")}</th>${sides.map((side,i) =>
        `<th><button data-cut="${i}" aria-pressed="${i===cut}">${cutName(i)}</button></th>`).join("")}
        <th>${tr("Min / r","最小值 / r")}</th></tr></thead>
      <tbody>${rows.map((row,j)=>`<tr><th scope="row">${names[j]}</th>
        ${row.map((v,i)=>`<td class="${i===cut?"col":""}"><span class="${v===minima[j]?"min b"+j:""}">${v}</span></td>`).join("")}
        <td>${fraction(minima[j],r)}</td></tr>`).join("")}</tbody></table>`;
    const cmp = score * 10000 === gamma*r ? "=" : excluded ? "&lt;" : "&gt;";
    const first = checks.find(c=>!c.pass);
    const text = single ?
      tr("At cut ","在割 ")+first.side+tr(", the branches supply at most "," 上，两项合计至多 ")+first.sum+tr(" against a required rank of ","，而所需秩至少为 ")+required+tr(".","。") :
      excluded ? tr("Each branch has a bottleneck. Their minimum ratios add up to less than the required threshold.","每个分支都有自己的瓶颈。分支最小比值之和低于必要阈值。") :
      !normal ? tr("This ordering gives no obstruction. Switch to ABCD to test another chain.","当前顺序尚未发现障碍。切换到 ABCD 可检验另一条割链。") :
      tr("The bound leaves room for a construction. Feasibility still needs a witness.","这个下界允许存在构造，仍需给出具体实现。");
    verdict(single ? tr("Single cut","单割") : tr("Joint bound","联合界"),
      bad ? tr("Ruled out","已排除") : tr("Inconclusive","尚无定论"),
      bad?"bad":"neutral",single ? `<strong>${first.sum}</strong> &lt; ${required}` :
      `<strong>${ratio}</strong> ${cmp} ${threshold}`,text);
    return out;
  }

  const diagramPoint = ([x,y]) => [24+48*x,384-48*y];
  function canMove(i,x,y) {
    return x >= 1 && x <= 13 && y >= 1 && y <= 7 &&
      !state.geometry.points.some(([a,b],j)=> j!==i && x===a && y===b);
  }
  function move(i,x,y) {
    if (!canMove(i,x,y)) return;
    state.geometry.points[i] = [x,y];
    state.geometry.active = i;
    render();
  }
  function geometryView(s) {
    const {points,bits,active} = s, out = geometry(points,bits);
    const {polygon,lengths,width,price} = out;
    header(tr("One shared index.","共享一个指标，"),tr("What does it cost?","需要多少代价？"),
      tr("Drag the sites. Only the convex hull changes the price of a shared label in the plane.","拖动各点。在平面上，固定维数的共享指标价格只取决于这些点的凸包。"));
    const vertices = polygon.map(diagramPoint);
    const selected = polygon.includes(points[active]);
    const desc = points.map((p,i)=>"ABCD"[i]+" ("+p.join(", ")+")").join(", ");
    $("#stage").innerHTML = `<div class="overline"><span class="hint">${tr("Drag any point","拖动任意点")}</span><button data-shape class="order">${tr("Make collinear","设为共线")} ⇥</button></div>
      <svg class="picture plane" role="img" aria-label="${desc}" viewBox="0 0 720 408">
        ${defs}
        <path stroke="#d7d5e8" stroke-width="1" d="${range(13).map(i=>"M"+(72+i*48)+" 28V380").join("")}${range(7).map(i=>"M50 "+(48+i*48)+"H670").join("")}"/>
        ${poly(vertices,0,6)}
        ${points.map((p,i)=>site("ABCD"[i],diagramPoint(p),polygon.includes(p)?colors[0]:colors[1],active===i,true)).join("")}
      </svg>`;
    $("#data").innerHTML = `<div class="stats">
      <div><span>${tr("Hull vertices","凸包顶点")}</span><b>${vertices.length} / 4</b></div>
      <div><span>${tr("Width W","几何宽度 W")}</span><b>${number(width)}</b></div>
      <div><span>${tr("Label bits","标签比特数")}</span><b>${bits}</b></div>
      </div>`;
    verdict(tr("Price w","几何价格 w"),tr("Bit-distance","比特距离"),"neutral",
      `<strong>${number(price)}</strong>`,
      tr("Half the hull perimeter × log₂ d. ","凸包半周长 × log₂ d。")+
      (selected ? tr("The selected point is a hull vertex.","所选点是凸包顶点。") :
      tr("The selected point can be removed without changing the hull.","去掉当前选中的点，凸包不变。")));
    return out;
  }
  function rankView(s) {
    const {r,h,e} = s, out = rank(r,h,e);
    const {lower,upper,exact} = out;
    header(tr("Small errors.","一点误差，"),tr("How much rank?","能省多少秩？"),
      tr("Approximate an identity matrix on a rational grid, with corrections by multiples of eight.","用有理格上的矩阵逼近单位阵，允许逐项加 8 的整倍数。"));
    const n = Math.ceil(Math.sqrt(1.7*r)), rows = Math.ceil(r/n);
    const size = Math.min(64,568/n,284/rows);
    const cell = size*.80, left=(720-(n-1)*size)/2, top=(340-(rows-1)*size)/2;
    const names = [tr("Required","必需"),tr("Undecided","未定"),tr("Removable","可删")];
    const values = [lower,upper-lower,r-upper];
    const desc = names.map((name,i)=>name+" "+values[i]).join(", ");
    $("#stage").innerHTML = `<div class="overline"><span class="hint">${tr("One tile per rank unit","每格代表一个秩单位")}</span><span class="hint">I<sub>${r}</sub> = Z + G + E</span></div>
      <svg class="picture" role="img" aria-label="${desc}" viewBox="0 0 720 340">
      <defs><pattern id="hatch" width="7" height="7" patternTransform="rotate(40)" patternUnits="userSpaceOnUse">
       <rect width="7" height="7" fill="#fff2e9"/><path d="M0 0V7" stroke="#ec9569" stroke-width="3"/></pattern>
       <linearGradient id="tile" x2=".8" y2="1"><stop stop-color="#866fff"/><stop offset="1" stop-color="#593bd8"/></linearGradient>
      </defs>
      ${range(r).map(i=>`<rect x="${left+(i%n)*size-cell/2}" y="${top+Math.floor(i/n)*size-cell/2}" width="${cell}" height="${cell}"
       rx="${cell*.2}" fill="${i<lower?"url(#tile)":i<upper?"url(#hatch)":"#ebeaf5"}"
       stroke="${i<lower?"#5941d2":i<upper?"#e48d56":"#ceccdc"}"/>`).join("")}
      </svg>`;
    $("#data").innerHTML = `<div class="stats">${names.map((name,i)=>`<div><span class="branch b${i}"><i></i>${name}</span><b>${values[i]}</b></div>`).join("")}</div>`;
    verdict(tr("Minimum rank","最小秩"),exact?tr("Exact","精确值"):tr("Bounds","上下界"),exact?"good":"neutral",
      exact?`<strong>${lower}</strong>`:`<strong>${lower}</strong> – ${upper}`,
      exact ? tr("The error-row bound meets the rank achieved by dropping diagonal entries.","按误差行计数得到的下界与删去对角元得到的上界相同。") :
      tr("Deleting erroneous rows gives the lower bound. Truncating the diagonal gives the upper bound.","删除有错行给出下界。截断对角元给出上界。"));
    return out;
  }

  function explain(out) {
    const ref = (path, id) => `<a href="${repo}/blob/main/skills/mathforge/references/${lang()}/atg-${path}.md">${tr("Read the derivation","查看推导")} · ${id} ${icon("arrow")}</a>`;
    let body;
    if (tab === "cuts") {
      const {r,d} = state.cuts;
      const {rows,minima,ratio,threshold,required,checks,passed} = out;
      const sums = checks.map(({side, sum, pass})=> `<span class="badge ${pass?"good":"bad"}">${side} · ${sum} ${pass?"≥":"&lt;"} ${required}</span>`);
      body = `<h3>${tr("One order for both branches","两项必须共用同一顺序")}</h3>
        <p>${tr(`A label with ${r} values is shared by A, B, C and D. It contributes rank ${r} to each nontrivial cut. Each branch is a local image of a ${d}-valued label on its three named sites, with a trivial fourth leg. Its rank is at most ${d} across a split label and 1 otherwise. The entrywise integral sum Z may be corrected by multiples of 6. Error ε is relative to the target Frobenius norm.`,
        `目标为 A、B、C、D 共享的 ${r} 值标签，在任一非平凡割的秩均为 ${r}。两个分支各由指定三点上的 ${d} 值共享标签经局部映射得到，第四点补平凡腿。跨割时秩至多 ${d}，否则至多 1。两项之和 Z 逐项为整数，允许加 6 的整倍数修正。ε 为相对 Frobenius 误差。`)}</p>
        <p>${tr(`A separate cut needs combined rank at least ⌈r(1 − ε²)⌉ = ${required}. Each label below names one side of a cut. ${passed} of 7 pass.`,
        `每个割都要求合计秩至少为 ⌈r(1 − ε²)⌉ = ${required}。下方以割的一侧命名，7 个单割中有 ${passed} 个通过。`)}</p>
        <div class="allcuts">${sums.join("")}</div>
        <p>${tr("The joint test takes each branch’s smallest rank cap along one common chain. Divide each by the target rank, then add. The result must reach 1 − ε².",
        "联合检验要求在同一条前缀割链上，先取各支的最小秩上限，分别除以目标秩，再相加。总和必须达到 1 − ε²。")}</p>
        <div class="mathline">min(${rows[0].join(", ")}) / ${r} + min(${rows[1].join(", ")}) / ${r} = ${ratio} &nbsp; ${tr("vs.","对比")} &nbsp; 1 − ε² = ${threshold}</div>
        <p>${tr("For this single shared label, contract each interior site with an independent random sign per coordinate. The target becomes a signed identity. Squared error is preserved in expectation, so some contraction costs at most ε²r. Each contracted branch has rank bounded by every prefix cap. Delete error rows and their matching columns. The remaining minor is invertible modulo 6, proving the inequality.",
        "此处只有一个共享标签。在内部各点的各坐标上独立取随机正负号收缩，目标变成带符号单位阵。平方误差的期望不变，所以某次收缩的平方误差至多 ε²r。每个收缩分支的秩不超过任一前缀秩上限。删去有错行和同名列，余下子式模 6 可逆，即得此界。")}</p>${ref("rank","R1 · R3")}`;
    } else if (tab === "rank") {
      const {r,h,e} = state.rank;
      body = `<h3>${tr("An invertible minor survives","保留下来的可逆子式")}</h3>
        <p>${tr("Assume I = Z + G + E, hZ integral, G divisible by 8 and ‖E‖² ≤ ε²r in Frobenius norm. Any nonzero entry of E costs at least 1/h² in squared error. Delete affected rows and matching columns. The remaining principal minor is the identity modulo 8. Z also cannot vanish when ε < 1.",
        "假设 I = Z + G + E，hZ 为整矩阵，G 逐项可被 8 整除，且 Frobenius 范数满足 ‖E‖² ≤ ε²r。每个非零误差至少消耗 1/h² 的平方误差。删除有错行和同名列，余下主子阵模 8 是单位阵。ε < 1 时 Z 也不可能为零。")}</p>
        <div class="mathline">max(1, r − ⌊rh²ε²⌋) = ${out.lower} &nbsp; · &nbsp; r − ⌊rε²⌋ = ${out.upper}</div>
        <p>${tr(`For the upper bound drop ${r-out.upper} diagonal ones and use G = 0. The tiles visualize counts, without fixing a basis of surviving directions. The Python tool also checks a determinant inequality that can improve the lower bound.`,
        `上界只需去掉 ${r-out.upper} 个对角上的 1，令 G = 0。色块只表示数量，未指定保留方向的基。Python 工具还会检查可能加强下界的行列式不等式。`)}</p>${ref("rank","R1")}`;
    } else {
      body = `<h3>${tr("A price set by the convex hull","由凸包决定的价格")}</h3>
        <p>${tr("All four sites share a single d-valued label. In a compatible ordinary spectrum on the Euclidean plane its price is W log₂ d. W is half the convex hull perimeter. When the points are collinear, count the segment in both directions.",
        "四点共用一个 d 值指标。在整个欧氏平面上的相容普通谱系统中，价格为 W log₂ d。W 是凸包半周长。共线时，线段按往返计算。")}</p>
        <div class="mathline">W ≈ (${out.lengths.map(number).join(" + ")}) / 2 ≈ ${number(out.width)} &nbsp; · &nbsp; w ≈ ${number(out.price)}</div>
        <p>${tr("Numbers are rounded to three decimals. This spectral value alone does not give a one-shot network construction. The Python tool encloses irrational values between two decimal endpoints.",
        "页面数值四舍五入至三位小数。该谱值本身不能给出一次性网络构造。Python 工具会给出无理数的外包区间。")}</p>${ref("geometry","G2")}`;
    }
    $("#explain").innerHTML = body;
  }
  const command = out => `'${JSON.stringify(out.input)}' | python skills/mathforge/scripts/atg.py ${out.command}`;
  function replay(out) {
    $("#replay").innerHTML = `<h3>${tr("Reproduce this setting","复算当前设置")}</h3>
      <p>${tr("Run in PowerShell or bash from the repository root with Python 3.10+. In an installed skill directory, replace skills/mathforge/scripts/ with scripts/.",
              "在仓库根目录用 PowerShell 或 bash 执行，需要 Python 3.10 以上。在安装后的技能目录内，路径前缀改为 scripts/。")}</p>
      <div class="command"><code>${escape(command(out))}</code><button class="plain" data-copy="cmd" aria-label="${tr("Copy command","复制命令")}">${icon("copy")}</button></div>
      <button class="plain" data-copy="json">${icon("copy")}${tr("Copy input JSON","复制输入 JSON")}</button>`;
  }
  function aiPrompt() {
    const s = state[tab];
    const task = tab==="cuts" ?
      tr(`Let Y be the sum over i=1,…,${s.r} of eᵢ ⊗ eᵢ ⊗ eᵢ ⊗ eᵢ on ABCD. Let Z be the sum of two real local images of a ${s.d}-valued equality label, one on ABC and one on BCD, with a trivial leg at the missing site. Only the sum Z must be integral. Allow any entrywise multiples G of 6. Can ‖Y−Z−G‖F be at most ${s.e}% of ‖Y‖F? Check single cuts and the common order ${s.order}. If needed, try another order.`,
      `令 Y 为 ABCD 四点共享的 ${s.r} 值标准相等张量。Z 为两项之和，分别由 ABC、BCD 上 ${s.d} 值的相等标签经实局部映射得到，缺席点补平凡腿。只要求 Z 总和逐项为整数，另允许逐项加 6 的任意整倍数 G。‖Y−Z−G‖F 能否不超过 ‖Y‖F 的 ${s.e}%？检查单割及共同顺序 ${s.order}，必要时尝试其他顺序。`) :
      tab==="geometry" ? tr(`The planar sites ${JSON.stringify(last.input.points)} share a standard equality label of dimension ${2**s.bits}. Compute its Euclidean ATG price in bit-distance units. Describe which sites change the hull and give a reproducible calculation.`,
      `平面上的点 ${JSON.stringify(last.input.points)} 共享一个 ${2**s.bits} 值的标准相等指标。求其欧氏 ATG 价格，使用比特距离单位。说明哪些点是凸包顶点，给出可复算的计算。`) :
      tr(`Approximate I of size ${s.r} by Z+G with ${s.h}Z integral, G entrywise a multiple of 8, and relative Frobenius error at most ${s.e}%. Bound the minimum real rank of Z from both sides. Give the truncation witness and distinguish bounds from any proved optimum.`,
      `用 Z+G 逼近 ${s.r} 阶单位阵，${s.h}Z 逐项为整数，G 逐项为 8 的整倍数，相对 Frobenius 误差不超过 ${s.e}%。给出 Z 的最小实秩的双向界与截断构造，区分估计和已证明最优值。`);
    return task + tr(" Give a checkable proof and state any gap."," 请给出可核查的证明，指出尚未解决的部分。");
  }
  function render() {
    const s = state[tab];
    last = tab === "cuts" ? cutsView(s) : tab === "rank" ? rankView(s) : geometryView(s);
    refreshControls();
    if (!$("#explain").hidden) explain(last);
    if (!$("#replay").hidden) replay(last);
  }
  function renderLab() {
    $$("[data-lab]").forEach(el=>el.setAttribute("aria-pressed",String(tab===el.dataset.lab)));
    document.querySelector(".work").dataset.mode = tab;
    controls();
    render();
  }
  function toggleDrawer(panel) {
    const open = $("#"+panel).hidden;
    ["explain","replay"].forEach(id => {
      const active = id===panel && open;
      $("#"+id).hidden = !active;
      $("#"+(id==="explain"?"why":"export")).setAttribute("aria-expanded",String(active));
    });
    if (open) (panel==="explain"?explain:replay)(last);
  }
  $("#params").addEventListener("input",event => {
    if (event.target.matches("input")) {
      state[tab][event.target.dataset.param] = Number(event.target.value);
      render();
    }
  });
  $("#lab").addEventListener("click",event => {
    const b = event.target.closest("button");
    if (!b) return;
    const t = b.dataset;
    const s = state[tab];
    if (b.id==="share") return copy(urlForLab().href);
    if (b.id==="forAI") return copy(aiPrompt());
    if (b.id==="why") return toggleDrawer("explain");
    if (b.id==="export") return toggleDrawer("replay");
    if (t.copy) return copy(t.copy==="cmd" ? command(last) : JSON.stringify(last.input));
    if (t.lab) {tab = t.lab; setLink(); renderLab(); return;}
    if (b.id==="resetLab") { state[tab] = defaults()[tab]; render(); return; }
    if (t.value != null) s[t.param] = Number(t.value);
    else if (t.cut != null) s.cut = Number(t.cut);
    else if (t.step) s.cut = (s.cut+Number(t.step)+3)%3;
    else if ("swap" in t) s.order = s.order==="ABCD"?"BADC":"ABCD";
    else if ("shape" in t) s.points = [[1,4],[13,4],[5,4],[9,4]];
    else if (t.dx != null) {
      const [x,y] = s.points[s.active];
      return move(s.active,x+Number(t.dx),y+Number(t.dy));
    } else return;
    const focused = document.activeElement===b;
    render();
    if (focused && t.step) $('[data-step="'+t.step+'"]').focus({preventScroll:true});
    if (focused && t.cut!=null) $('[data-cut="'+t.cut+'"]').focus({preventScroll:true});
    if (focused && "swap" in t) $("[data-swap]").focus({preventScroll:true});
    if (focused && "shape" in t) $("[data-shape]").focus({preventScroll:true});
  });
  let drag = null;
  const stage = $("#stage");
  stage.addEventListener("pointerdown",ev => {
    const p = ev.target.closest("[data-point]");
    if (!p || tab!=="geometry" || drag || ev.button!==0) return;
    ev.preventDefault();
    stage.setPointerCapture(ev.pointerId);
    const i = "ABCD".indexOf(p.dataset.point);
    drag = {id:ev.pointerId,i};
    state.geometry.active = i;
    render();
  });
  stage.addEventListener("pointermove",ev=>{
    if (tab!=="geometry" || drag?.id!==ev.pointerId) return;
    const svg = stage.querySelector(".plane");
    const {x,y} = new DOMPoint(ev.clientX,ev.clientY).matrixTransform(svg.getScreenCTM().inverse());
    move(drag.i,Math.round((x-24)/48),Math.round((384-y)/48));
  });
  for (const type of ["pointerup","lostpointercapture","pointercancel"]) {
    stage.addEventListener(type,ev=>{if (drag?.id===ev.pointerId) drag = null;});
  }

  const bank = window.MATHFORGE_QUIZ;
  const qAnswers = new Map();
  let cursor = 0;
  const topicName = key => ({
    logic:tr("Proof review","证明审查"),rank:tr("Rank","秩与误差"),cuts:tr("Joint cuts","联合割"),
    geometry:tr("Geometry","几何"),local:tr("Local choices","局部选择"),limits:tr("Limits & scope","极限与适用范围")
  })[key];
  function quiz() {
    const q = bank[cursor];
    const picked = qAnswers.get(cursor);
    const correct = q.answer===picked;
    const score = [...qAnswers].filter(([i,a]) => bank[i].answer===a).length;
    $("#jump").innerHTML = bank.map(({id,topic},i)=> `<option value="${i}" ${i===cursor?"selected":""}>${id} · ${topicName(topic)}</option>`).join("");
    $("#score").textContent = tr(`${qAnswers.size} / ${bank.length} answered · ${score} correct`,`已答 ${qAnswers.size} / ${bank.length} · 答对 ${score}`);
    $("#track").innerHTML = bank.map((t,i)=>`<button data-q="${i}" class="${i===cursor?"now":""} ${qAnswers.has(i)?(qAnswers.get(i)===t.answer?"yes":"no"):""}" aria-label="${t.id}" aria-current="${i===cursor}"></button>`).join("");
    const explanation = !picked ? "" : `<div class="reason ${correct?"yes":"no"}" role="status"><b>${correct?tr("Correct","正确"):tr("Answer","答案")} · ${q.answer}</b><span>${escape(q.reason[lang()])}</span></div>`;
    const problem = $("#problem");
    problem.innerHTML = `<h3 id="question" tabindex="-1">${escape(q.question[lang()])}</h3>
      <div class="options" role="group" aria-labelledby="question">${q.choices.map((opt,i)=>{
        const letter = "ABCD"[i];
        const cls = !picked?"":letter===q.answer?"yes":letter===picked?"no":"";
        return `<button ${picked?"disabled":""} class="${cls}" data-answer="${letter}"><b>${letter}</b>${escape(opt[lang()])}${cls==="yes"?icon("check"):""}</button>`;
      }).join("")}</div>${explanation}`;
    $("#prev").disabled = cursor===0;
    $("#next").disabled = cursor===bank.length-1 && qAnswers.size===bank.length;
    $("#next span").textContent = cursor===bank.length-1 && qAnswers.size<bank.length ? tr("Next open","未答题") : tr("Next","下一题");
    $("#restart").disabled = qAnswers.size===0;
  }
  $("#jump").onchange = ev=>{cursor=Number(ev.target.value); quiz();};
  $("#benchmark").addEventListener("click",ev=>{
    const b = ev.target.closest("button");
    if (!b) return;
    if (b.id==="prompt") {
      const q=bank[cursor];
      return copy(q.question[lang()]+"\n"+q.choices.map((v,i)=>"ABCD"[i]+". "+v[lang()]).join("\n")+
        tr("\nChoose one letter. Give a short argument and check assumptions.","\n单选。给出选项、简短推导和前提核对。"));
    }
    const t=b.dataset;
    if (t.answer && !qAnswers.has(cursor)) qAnswers.set(cursor,t.answer);
    else if (t.q!=null) cursor=Number(t.q);
    else if (b.id==="next") cursor=cursor<bank.length-1 ? cursor+1 : bank.findIndex((_,i)=>!qAnswers.has(i));
    else if (b.id==="prev") cursor--;
    else if (b.id==="restart") {
      if (!window.confirm(tr("Clear all answers and start over?","清空全部答案并重新开始？"))) return;
      cursor=0; qAnswers.clear();
    } else return;
    quiz();
    if (t.q != null || b.id==="prev" || b.id==="next") {
      $("#question").focus({preventScroll:true});
      if ($("#question").getBoundingClientRect().top<0) $("#question").scrollIntoView({block:"center"});
    }
  });
  $("#copyInstall").onclick = ()=>copy($("#installcmd").textContent);
  $("#language").onclick = ()=>{
    zh=!zh; setLink(); limitButtons(); renderLab(); quiz();
  };
  function updateNav() {
    let active = "lab";
    if ($("#benchmark").getBoundingClientRect().top<window.innerHeight*.45) active="benchmark";
    if ($("#install").getBoundingClientRect().top<window.innerHeight*.67) active="install";
    $$("nav a").forEach(a => a.classList.toggle("here",a.hash==="#"+active));
  }
  window.addEventListener("scroll",updateNav,{passive:true});
  limitButtons();
  renderLab();
  quiz();
  updateNav();
})();
