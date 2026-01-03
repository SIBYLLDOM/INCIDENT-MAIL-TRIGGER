import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

EMAIL = "stevejerald632@gmail.com"
APP_PASSWORD = "yvxh hprt szid zedh"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def send_incident_mail(data: dict):
    print("📧 Sending incident mail...")

    msg = MIMEMultipart("related")
    msg["From"] = EMAIL
    msg["To"] = EMAIL
    msg["Subject"] = f"🚨 Meril Incident Alert | {data['incident_id']}"

    alt = MIMEMultipart("alternative")
    msg.attach(alt)

    html = f"""
<!DOCTYPE html>
<html>
<body style="margin:0; padding:0; background:#f4f6f8;">

<table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f6f8;">
  <tr>
    <td align="center">

      <table width="100%" cellpadding="0" cellspacing="0"
             style="max-width:600px; background:#ffffff; border-radius:8px; overflow:hidden;">

        <!-- HEADER -->
        <tr>
          <td align="center" style="background:#0b5394; padding:16px;">
            <img src="cid:meril_logo" width="120"
                 style="display:block; margin:0 auto 8px auto;" />
            <div style="color:#ffffff; font-size:18px; font-weight:bold;">
              MERIL INCIDENT ALERT
            </div>
          </td>
        </tr>

        <!-- CONTENT -->
        <tr>
          <td style="padding:16px; font-family:Arial; font-size:14px; color:#333;">
            <table width="100%" cellpadding="8" cellspacing="0">

              <tr><td><b>Incident ID</b></td><td>{data['incident_id']}</td></tr>
              <tr><td><b>Severity</b></td><td style="color:#d32f2f;"><b>{data['severity']}</b></td></tr>
              <tr><td><b>Status</b></td><td>{data['status']}</td></tr>
              <tr><td><b>Reason</b></td><td>{data['reason']}</td></tr>
              <tr><td><b>Product Category</b></td><td>{data['product_category']}</td></tr>
              <tr><td><b>Organisation</b></td><td>{data['organisation']}</td></tr>
              <tr><td><b>Incident Date</b></td><td>{data['incident_date']}</td></tr>
              <tr><td><b>Last Modified</b></td><td>{data['last_modified']}</td></tr>

            </table>
          </td>
        </tr>

        <!-- BUTTON -->
        <tr>
          <td align="center" style="padding:20px;">
            <a href="#"
               style="display:inline-block; width:80%; max-width:260px;
                      padding:14px 0; background:#28a745; color:#ffffff;
                      text-decoration:none; font-size:16px;
                      font-weight:bold; border-radius:6px;">
              Resolve Incident
            </a>
          </td>
        </tr>

        <!-- FOOTER -->
        <tr>
          <td align="center" style="padding:12px; font-size:12px; color:#777;">
            This is an automated alert from
            <b>Meril Tender Automation System</b>
          </td>
        </tr>

      </table>

    </td>
  </tr>
</table>

</body>
</html>
"""

    alt.attach(MIMEText(html, "html"))

    # Attach logo as CID image
    with open("app/img/meril.png", "rb") as img:
        logo = MIMEImage(img.read())
        logo.add_header("Content-ID", "<meril_logo>")
        logo.add_header("Content-Disposition", "inline", filename="meril.png")
        msg.attach(logo)

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(EMAIL, APP_PASSWORD)
    server.sendmail(EMAIL, EMAIL, msg.as_string())
    server.quit()

    print("✅ Mail sent successfully")
