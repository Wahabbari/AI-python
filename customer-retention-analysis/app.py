import csv
import html
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

import analysis

CSV_PATH = Path("data/churn_data.csv")
FIELDNAMES = ["customerID", "tenure", "MonthlyCharges", "TotalCharges", "Contract", "Churn"]


def get_next_customer_id(rows: list[dict]) -> str:
    nums = []
    for r in rows:
        cid = r.get("customerID", "").strip()
        if cid.upper().startswith("C") and cid[1:].isdigit():
            nums.append(int(cid[1:]))
    next_num = max(nums, default=0) + 1
    return f"C{next_num:03d}"


def render_page(message: str = "") -> bytes:
    cleaned = analysis.load_and_clean(CSV_PATH)
    total = len(cleaned)
    churn_rate = cleaned["churn_flag"].mean() * 100 if total else 0.0
    mrr_risk = cleaned.loc[cleaned["churn_flag"] == 1, "monthlycharges"].sum() if total else 0.0
    avg_mrr = cleaned["monthlycharges"].mean() if total else 0.0

    rows = []
    if CSV_PATH.exists():
        with CSV_PATH.open("r", newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

    next_id = get_next_customer_id(rows)
    rows_html = ""
    for r in reversed(rows[-12:]):
        churn_val = r.get("Churn", "").strip()
        badge_cls = "badge-yes" if churn_val.lower() == "yes" else "badge-no"
        total_val = r.get("TotalCharges", "").strip() or "0.0"
        rows_html += f"""
        <tr>
          <td><strong>{html.escape(r.get('customerID', ''))}</strong></td>
          <td>{html.escape(r.get('tenure', ''))} mo</td>
          <td>${float(r.get('MonthlyCharges', 0) or 0):,.2f}</td>
          <td>${float(total_val):,.2f}</td>
          <td>{html.escape(r.get('Contract', ''))}</td>
          <td><span class="badge {badge_cls}">{html.escape(churn_val)}</span></td>
        </tr>"""

    banner = (
        f'<div class="toast">{html.escape(message)}</div>'
        if message
        else ""
    )
    ts = int(time.time() * 1000)

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Customer Retention & Revenue Dashboard</title>
  <style>
    :root {{
      --bg: #f1f5f9;
      --card: #ffffff;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #64748b;
      --primary: #2563eb;
      --primary-hover: #1d4ed8;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
    }}
    header {{
      background: #0f172a;
      color: #fff;
      padding: 1rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    header h1 {{ margin: 0; font-size: 1.2rem; font-weight: 600; }}
    header span {{ font-size: 0.85rem; color: #94a3b8; }}
    .layout {{
      max-width: 1320px;
      margin: 1.5rem auto;
      padding: 0 1.5rem;
      display: grid;
      grid-template-columns: 330px 1fr;
      gap: 1.5rem;
      align-items: start;
    }}
    @media (max-width: 960px) {{
      .layout {{ grid-template-columns: 1fr; }}
    }}
    .panel {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1.25rem;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
    }}
    .panel h2 {{
      margin: 0 0 1rem 0;
      font-size: 1rem;
      font-weight: 600;
      color: var(--text);
    }}
    .field {{ margin-bottom: 0.85rem; }}
    .field label {{
      display: block;
      font-size: 0.82rem;
      font-weight: 600;
      color: #334155;
      margin-bottom: 0.3rem;
    }}
    .field input, .field select {{
      width: 100%;
      padding: 0.55rem 0.7rem;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      font-size: 0.92rem;
      background: #fff;
    }}
    .field input:focus, .field select:focus {{
      outline: none;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
    }}
    .btn {{
      width: 100%;
      padding: 0.7rem;
      margin-top: 0.4rem;
      background: var(--primary);
      color: #fff;
      border: none;
      border-radius: 8px;
      font-size: 0.95rem;
      font-weight: 600;
      cursor: pointer;
    }}
    .btn:hover {{ background: var(--primary-hover); }}
    .toast {{
      background: #dcfce7;
      border: 1px solid #86efac;
      color: #166534;
      padding: 0.65rem 0.9rem;
      border-radius: 8px;
      font-size: 0.88rem;
      font-weight: 500;
      margin-bottom: 1rem;
    }}
    .kpis {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 1rem;
      margin-bottom: 1.25rem;
    }}
    @media (max-width: 720px) {{
      .kpis {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    .kpi {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1rem 1.15rem;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }}
    .kpi .label {{ font-size: 0.8rem; color: var(--muted); font-weight: 500; }}
    .kpi .value {{ font-size: 1.55rem; font-weight: 700; margin-top: 0.25rem; }}
    .kpi .value.danger {{ color: #dc2626; }}
    .charts {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.25rem;
      margin-bottom: 1.25rem;
    }}
    @media (max-width: 820px) {{
      .charts {{ grid-template-columns: 1fr; }}
    }}
    .chart-card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 0.9rem;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .chart-card img {{
      width: 100%;
      height: auto;
      display: block;
      border-radius: 6px;
    }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
    th {{
      text-align: left;
      padding: 0.65rem 0.75rem;
      background: #f8fafc;
      color: #475569;
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      border-bottom: 1px solid var(--border);
    }}
    td {{
      padding: 0.65rem 0.75rem;
      border-bottom: 1px solid #f1f5f9;
    }}
    tr:hover td {{ background: #f8fafc; }}
    .badge {{
      display: inline-block;
      padding: 0.18rem 0.55rem;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
    }}
    .badge-yes {{ background: #fee2e2; color: #b91c1c; }}
    .badge-no {{ background: #dcfce7; color: #15803d; }}
  </style>
</head>
<body>
  <header>
    <h1>Customer Retention & Revenue Analytics</h1>
    <span>Dataset: data/churn_data.csv</span>
  </header>

  <div class="layout">
    <aside class="panel">
      <h2>Add Customer Record</h2>
      {banner}
      <form method="POST">
        <div class="field">
          <label>Customer ID</label>
          <input name="customerID" value="{next_id}" required>
        </div>
        <div class="field">
          <label>Tenure (Months)</label>
          <input id="tenure" name="tenure" type="number" min="0" value="6" oninput="calcTotal()" required>
        </div>
        <div class="field">
          <label>Monthly Charges ($)</label>
          <input id="monthly" name="MonthlyCharges" type="number" step="0.01" min="0" value="75.00" oninput="calcTotal()" required>
        </div>
        <div class="field">
          <label>Total Charges ($)</label>
          <input id="total" name="TotalCharges" type="number" step="0.01" min="0" value="450.00" required>
        </div>
        <div class="field">
          <label>Contract Type</label>
          <select name="Contract">
            <option>Month-to-month</option>
            <option>One year</option>
            <option>Two year</option>
          </select>
        </div>
        <div class="field">
          <label>Churn Status</label>
          <select name="Churn">
            <option>No</option>
            <option>Yes</option>
          </select>
        </div>
        <button class="btn" type="submit">+ Save & Update Dashboard</button>
      </form>
    </aside>

    <main>
      <div class="kpis">
        <div class="kpi">
          <div class="label">Total Customers</div>
          <div class="value">{total}</div>
        </div>
        <div class="kpi">
          <div class="label">Overall Churn Rate</div>
          <div class="value danger">{churn_rate:.1f}%</div>
        </div>
        <div class="kpi">
          <div class="label">MRR at Risk</div>
          <div class="value danger">${mrr_risk:,.2f}</div>
        </div>
        <div class="kpi">
          <div class="label">Avg. Monthly Charge</div>
          <div class="value">${avg_mrr:,.2f}</div>
        </div>
      </div>

      <div class="charts">
        <div class="chart-card"><img src="/outputs/churn_by_contract.png?t={ts}" alt="Churn by Contract"></div>
        <div class="chart-card"><img src="/outputs/tenure_vs_charges.png?t={ts}" alt="Monthly Charges"></div>
      </div>

      <div class="panel">
        <h2>Recent Customer Records</h2>
        <table>
          <thead>
            <tr>
              <th>Customer</th>
              <th>Tenure</th>
              <th>Monthly</th>
              <th>Total</th>
              <th>Contract</th>
              <th>Churn</th>
            </tr>
          </thead>
          <tbody>{rows_html}</tbody>
        </table>
      </div>
    </main>
  </div>

  <script>
    function calcTotal() {{
      const t = parseFloat(document.getElementById('tenure').value) || 0;
      const m = parseFloat(document.getElementById('monthly').value) || 0;
      document.getElementById('total').value = (t * m).toFixed(2);
    }}
  </script>
</body>
</html>"""
    return page.encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args) -> None:
        pass

    def do_GET(self) -> None:
        if self.path.startswith("/outputs/"):
            img_name = Path(self.path.split("?")[0]).name
            img_path = Path("outputs") / img_name
            if img_path.exists() and img_path.suffix == ".png":
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.end_headers()
                self.wfile.write(img_path.read_bytes())
                return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(render_page())

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        data = parse_qs(self.rfile.read(length).decode("utf-8"))
        row = {col: data.get(col, [""])[0].strip() for col in FIELDNAMES}

        write_header = not CSV_PATH.exists() or CSV_PATH.stat().st_size == 0
        with CSV_PATH.open("a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            if write_header:
                writer.writeheader()
            writer.writerow(row)

        cleaned = analysis.load_and_clean(CSV_PATH)
        analysis.plot_charts(cleaned)

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(render_page(f"Saved {row['customerID']} and refreshed analytics."))


if __name__ == "__main__":
    cleaned = analysis.load_and_clean(CSV_PATH)
    analysis.plot_charts(cleaned)
    server = HTTPServer(("127.0.0.1", 8000), Handler)
    print("Dashboard running at http://127.0.0.1:8000 (Ctrl+C to stop)")
    server.serve_forever()