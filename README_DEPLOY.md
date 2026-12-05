# CardFlow eBay Account Deletion Webhook

This is a small standalone HTTPS webhook companion. Your CardFlow desktop/local Flask app remains on your PC; this service only receives eBay account-deletion notifications and answers eBay's endpoint verification challenge.

## Deploy to Render (free tier suitable for initial setup/testing)

1. Create a GitHub repository named `cardflow-ebay-webhook` and upload these three files (`app.py`, `requirements.txt`, `render.yaml`).
2. Sign in at https://render.com and choose **New → Web Service**. Connect your GitHub repository.
3. Set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
   - Instance type: Free (for initial setup)
4. In Render → Environment, add:
   - `EBAY_VERIFICATION_TOKEN` = a secret you create, 32–80 chars, only letters/numbers/underscore/hyphen
   - `EBAY_ENDPOINT_URL` = exact public URL + path, e.g. `https://YOUR-SERVICE.onrender.com/ebay/account-deletion`
5. After deploy, open the service URL plus `/` and check it returns `{"status":"online",...}`.
6. In eBay Developer Portal → Application Keys → Notifications, choose **Marketplace Account Deletion**:
   - Add your email and save it.
   - Enter the exact `EBAY_ENDPOINT_URL`.
   - Enter the exact same `EBAY_VERIFICATION_TOKEN`.
   - Save. eBay sends a GET challenge to validate the endpoint.
7. Once eBay validates it, use **Send Test Notification** and check Render Logs for the POST.

## Important
- The endpoint URL must be HTTPS and must match exactly in Render and eBay (including path and trailing slash; this example has no trailing slash).
- Keep the verification token secret; never put it in a public GitHub file or chat.
- This webhook returns HTTP 200 to notification POSTs. It currently logs the event only; it does NOT yet find/delete CardFlow's locally stored user data. That processing must be implemented before treating this as a complete production privacy-compliance solution.
- Render free services can sleep after 15 minutes idle and may restart. They are fine for initial verification but are not ideal for a dependable production webhook.
- This service is separate from the CardFlow app and does not host your shop or database.
