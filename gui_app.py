"""Desktop GUI launcher for Forensic Audit Trail."""

from finforensic_core.gui import launch
from finforensic_audit_trail.audit import analyze

if __name__ == "__main__":
    launch("Forensic Audit Trail", analyze, db_path="finforensic-audit-trail-cases.db")
