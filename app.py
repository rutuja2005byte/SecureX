import json
from pathlib import Path

import streamlit as st

st.title("Sentinel — Vulnerability Management")

report_path = Path("report.json")

if not report_path.exists():
    st.warning("Run Trivy to generate report.json first.")
    st.stop()

report = json.loads(report_path.read_text())
findings = []

for result in report.get("Results") or []:
    for vuln in result.get("Vulnerabilities") or []:
        findings.append({
            "CVE": vuln.get("VulnerabilityID"),
            "Package": vuln.get("PkgName"),
            "Installed": vuln.get("InstalledVersion"),
            "Fixed": vuln.get("FixedVersion") or "Not specified",
            "Severity": vuln.get("Severity", "UNKNOWN"),
        })

st.metric("Total findings", len(findings))
cols = st.columns(4)

for col, severity in zip(cols, ["CRITICAL", "HIGH", "MEDIUM", "LOW"]):
    col.metric(severity, sum(f["Severity"] == severity for f in findings))

st.dataframe(findings)

if not findings:
    st.info("No findings in this report. This does not prove the project is secure.")