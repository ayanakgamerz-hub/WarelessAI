name=SECURITY.md
# WarelessAI Security Notes

- Do NOT store secrets in code. Use environment variables (.env).
- Validate and sanitize uploads to prevent path traversal or resource exhaustion.
- Limit file size for uploads (default settings in frontend).
- For deployment: enable HTTPS, authentication, rate-limiting, and monitoring.