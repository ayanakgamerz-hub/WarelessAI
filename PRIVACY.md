name=PRIVACY.md
# WarelessAI Privacy Notes

- WarelessAI is designed for local and Colab use. By default it does not send data to external services.
- Avoid uploading sensitive identifiable information. The demo stores synthetic data under data/demo.
- Raw audio and image uploads are processed locally where possible and not retained unless explicitly saved by the user.
- Do not log raw journal text or transcripts. Logs should only contain metadata and non-sensitive diagnostic info.
- For production use: implement strong encryption at rest, user consent flows, and retention policies.