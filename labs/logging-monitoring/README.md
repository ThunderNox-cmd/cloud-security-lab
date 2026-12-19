# Lab 4: Logging, Monitoring & Detection

- **Objective:** Detect failed logins, IAM policy edits, storage permission changes, network rule updates, and disabled CloudTrail logging.
- **Run Offline:** `python3 scripts/auditing/event_detector.py assessments/configuration-review/synthetic-cloud-events.json`
- **False-Positive Considerations:** Approved Terraform CI runs trigger IAM/SG/storage policy events—correlate with approved change tickets and CI actor ARNs.
