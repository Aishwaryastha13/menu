# import os
# from django.apps import apps
# from django.conf import settings
# from django.core.mail import EmailMultiAlternatives, send_mail
# from django.contrib.auth.models import Group
# from bme.tenant.utils import get_hospital_name

# def get_department_incharge_emails(group_name):
#     User = apps.get_model(settings.AUTH_USER_MODEL)
#     group = Group.objects.get(name=group_name)
#     recipient_list = User.objects.filter(groups=group).values_list('email', flat=True)
#     recipient_list= [email for email in recipient_list if email]
#     return recipient_list


# def get_admin_emails():
#     User = apps.get_model(settings.AUTH_USER_MODEL)
#     recipient_list = User.objects.filter(is_superuser=True).values_list('email', flat=True)
#     recipient_list= [email for email in recipient_list if email]
#     return recipient_list


# def get_biomedical_engineer_emails(group_name):
#     User = apps.get_model(settings.AUTH_USER_MODEL)
#     group = Group.objects.get(name=group_name)
#     recipient_list = User.objects.filter(groups=group).values_list('email', flat=True)
#     recipient_list= [email for email in recipient_list if email]
#     return recipient_list

# ### HTML email msg in signal ###   
# def generate_html_email(subject, message, data_dict, hospital, button_link=None, button_label="View Details"):
#     html_message = f"""
#     <!DOCTYPE html>
#     <html lang="en">
#     <head>
#         <meta charset="UTF-8">
#         <meta name="viewport" content="width=device-width, initial-scale=1.0">
#         <title>{subject}</title>
#         <style>
            
#             body {{
#                 font-family: 'Arial', sans-serif;
#                 background-color: #f2f4f7;
#                 margin: 0;
#                 padding: 20px;
#             }}
#             .container {{
#                 max-width: 700px;
#                 margin: auto;
#                 background-color: #ffffff;
#                 padding: 30px;
#                 border-radius: 8px;
#                 box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
#                 font-size: 16px;
#             }}
#             /* Header */
#             .header {{
#                 background-color: #007bff; 
#                 color: white;
#                 padding: 20px;
#                 text-align: center;
#                 border-radius: 8px;
#             }}
#             .header h1 {{
#                 margin: 0;
#                 font-size: 28px;
#             }}
#             /* Content */
#             .content {{
#                 padding: 20px;
#                 color: #333;
#                 line-height: 1.6;
#             }}
#             .content p {{
#                 margin: 15px 0;
#             }}
#             .content .field {{
#                 font-weight: bold;
#                 color: #007bff; /* Light blue for field labels */
#             }}
#             .content .value {{
#                 color: #555;
#                 font-size: 16px;
#                 padding-left: 10px;
#             }}
#             .content .divider {{
#                 border-top: 1px solid #ddd;
#                 margin: 20px 0;
#             }}
#             /* Table */
#             .details-table {{
#                 width: 100%;
#                 border-collapse: collapse;
#                 margin-top: 20px;
#             }}
#             .details-table th, .details-table td {{
#                 padding: 12px;
#                 text-align: left;
#                 border-bottom: 1px solid #ddd;
#             }}
#             .details-table th {{
#                 background-color: #007bff; 
#                 color: white;
#             }}
#             .details-table td {{
#                 background-color: #f9f9f9;
#             }}
#             /* Footer */
#             .footer {{
#                 text-align: center;
#                 font-size: 14px;
#                 color: #888;
#                 padding: 10px 0;
#                 border-top: 1px solid #ddd;
#             }}
#             .footer a {{
#                 color: #007bff; /* Blue color for footer link */
#                 text-decoration: none;
#             }}
#             /* Responsiveness */
#             @media (max-width: 600px) {{
#                 .container {{
#                     padding: 20px;
#                 }}
#                 .header h1 {{
#                     font-size: 22px;
#                 }}
#             }}
#         </style>
#     </head>
#     <body>
#         <div class="container">
#             <!-- Header Section -->
#             <div class="header">
#                 <h1>{subject}</h1>
#             </div>

#             <!-- Content Section -->
#             <div class="content">
#                 <p>{message}</p>

#                 <!-- Table to display details -->
#                 <table class="details-table">
#                     <tbody>
#     """

#     for key, value in data_dict.items():
#         html_message += f"""
#                     <tr>
#                         <th>{key}</th>
#                         <td class="value">{value}</td>
#                     </tr>
#         """

#     if button_link:
#         html_message += f"""
#                 <tr>
#                     <td colspan="2" style="text-align:center;">
#                         <a href="{button_link}" target="_blank" class="button">{button_label}</a>
#                     </td>
#                 </tr>
#         """
    
#     html_message += f"""
#                 </tbody>
#                 </table>

#                 <div class="content"></div>
#                 <p>Please review the details and take necessary actions.</p>
#             </div>

#             <!-- Footer Section -->
#             <div class="footer">
#                 <p>Thank you for your attention.</p>
#                 <p>{hospital}</p>
#                 <p>National Innovation Center, Nepal | <a href="mailto:support@nicnepal.org">Contact Support</a></p>
#             </div>
#         </div>
#     </body>
#     </html>
#     """
#     return html_message

# def send_notification_email(subject, message, data_dict, recipient_list, button_link=None, button_label="View Details"):
#     hospital = get_hospital_name(os.getenv('tenant'))
#     html_content = generate_html_email(subject, message, data_dict, hospital, button_link, button_label)
#     plain_message = f"{message}\n\n" + '\n'.join(f'{key}: {value}' for key, value in data_dict.items())
#     msg = EmailMultiAlternatives(
#         subject,
#         plain_message,
#         settings.DEFAULT_FROM_EMAIL,
#         recipient_list,
#     )
#     msg.attach_alternative(html_content, "text/html")
#     msg.send()

# ### HTML email msg for equipment bulk upload ##
# def format_errors_as_html(errors, total, fail, hospital, section): 
#     if errors == []:
#         return f"""
#                 <p>Hello! There,

#                 The Excel file for {section} has been successfully imported into the system. A total of <b>{total}</b> records were processed.
                
#                 </p>
#                 <p>Thank you,<br>{hospital}<br>National Innovation Center, Nepal</p>
#         """
#     success = total - fail
#     message = f"""
#     <p>Hello! There,</p>
#     <p>The following errors occurred while processing the {section} data:</p>
#     <div style="margin:10p">
#         <b>Total:{total}</b> ||
#         <b>Success:{success}</b> ||
#         <b>Failed:{fail}</b> 
#     </div>
#     <table border="1" cellpadding="5" cellspacing="0" style="border-collapse: collapse; width: 100%;">
#         <thead>
#             <tr>
#                 <th style="background-color: #f2f2f2;">S/N</th>
#                 <th style="background-color: #f2f2f2;">{section}</th>
#                 <th style="background-color: #f2f2f2;">Error</th>
#             </tr>
#         </thead>
#         <tbody>
#     """
#     for index, error in enumerate(errors):
#         index +=1
#         message += f"""
#             <tr>
#                 <td style="padding: 8px; border: 1px solid #ddd;">{index}</td>
#                 <td style="padding: 8px; border: 1px solid #ddd;">{error[section]}</td>
#                 <td style="padding: 8px; border: 1px solid #ddd;">{error['error']}</td>
#             </tr>
#         """
#     message += f"""
#         </tbody>
#     </table>
#     <p>Best regards,<br>{hospital}<br>National Innovation Center, Nepal</p>
#     """
#     return message


# def send_html_email_message(errors, email, total, fail, tenant, section):
#     """Function to send a beautifully formatted HTML email."""
#     subject = 'Excel File Upload'
#     hospital = get_hospital_name(tenant)
#     html_content = format_errors_as_html(errors, total, fail, hospital, section)
#     msg = EmailMultiAlternatives(
#         subject,
#         '', 
#         settings.DEFAULT_FROM_EMAIL,  
#         ['binaya.parajuli@nicnepal.org', email] 
#     )
#     msg.attach_alternative(html_content, "text/html")
#     msg.send()


# def send_reset_mail(subject, link, user):
#     html_message = f"""
#     <!DOCTYPE html>
#     <html>
#       <head>
#         <meta charset="UTF-8">
#         <title>Password Reset Request</title>
#         <style>
#           body {{
#             font-family: Arial, sans-serif;
#             line-height: 1.6;
#             background-color: #f5f5f5;
#             padding: 20px;
#             margin: 0;
#           }}
#           .email-container {{
#             max-width: 600px;
#             margin: 0 auto;
#             background-color: #fff;          /* White background for the container */
#             padding: 30px;
#             border-radius: 10px;
#             box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);  /* Stronger shadow for better visibility */
#             text-align: center;
#             color: #000;                     /* Black text */
#             border: 2px solid #e9eef6;      /* Border with the color #e9eef6 */
#           }}
#           h2 {{
#             margin-top: 0;
#             color: #007bff;                 /* Blue heading */
#           }}
#           p {{
#             font-size: 16px;
#             margin: 10px 0;
#           }}
#           .reset-button {{
#             display: inline-block;
#             padding: 12px 18px;
#             font-size: 16px;
#             background-color: #0056b3;
#             text-decoration: none;
#             border-radius: 5px;
#             margin-top: 15px;
#             border: none;
#             box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);  /* Button shadow for depth */
#           }}
#           .reset-button:hover {{
#             background-color: #007bff;
#           }}
#           .footer {{
#             margin-top: 20px;
#             font-size: 14px;
#           }}
#         </style>
#       </head>
#       <body>
#         <div class="email-container">
#           <h2>Password Reset Request</h2>
#           <p style="margin: 0; text-align: left; font-size: 16px; font-weight: bold;">Hello {user.username},</p>
#           <p>Someone, hopefully you, has requested to reset the password for your account.</p>
#           <p>If you did not perform this request, you can safely ignore this email.</p>
#           <p>Otherwise, click the button below to complete the process:</p>
#           <a href="{link}" class="reset-button" style="color: white;">Reset Password</a>
#           <p class="footer">Thank you!</p>
#           <p class="footer">Best regards,<br>National Innovation Center, Nepal</p>
#         </div>
#       </body>
#     </html>
#     """
    
#     plain_message = (html_message)
    
#     send_mail(
#         subject,
#         plain_message,
#         settings.EMAIL_HOST_USER,
#         [user.email],
#         html_message=html_message,
#         fail_silently=False,
#     )

# def send_password_reset_confirmation_email(user):
#     subject = "Your password was successfully reset!"
#     message = f"""
#     Hello {user.username},
    
#     Your password was successfully reset!
    
#     Username: {user.email}
#     Password: *** Successfully Reset ***
    
#     You can now login here: "https://{os.getenv('tenant')}.{settings.FE_HOST_URL}"

#     Thank you!

#     Best regards,  
#     National Innovation Center, Nepal
#     """
#     send_mail(
#         subject,
#         message,
#         settings.EMAIL_HOST_USER,
#         [user.email],
#         fail_silently=False,
#     )

# def send_tenant_mail(subject, username, password, backend_url, frontend_url, user):
#     html_message = f"""
#     <!DOCTYPE html>
#     <html>
#       <head>
#         <meta charset="UTF-8">
#         <title>{subject}</title>
#         <style>
#           body {{
#             font-family: Arial, sans-serif;
#             line-height: 1.6;
#             background-color: #f4f4f4;
#             padding: 20px;
#             margin: 0;
#           }}
#           .email-container {{
#             max-width: 600px;
#             margin: 0 auto;
#             background-color: #fff;
#             padding: 30px;
#             border-radius: 10px;
#             box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
#             text-align: left;
#             color: #333;
#             border: 2px solid #e9eef6;
#           }}
#           h2 {{
#             margin-top: 0;
#             color: #007bff;
#           }}
#           p {{
#             font-size: 16px;
#             margin: 10px 0;
#           }}
#           .reset-button {{
#             display: inline-block;
#             padding: 12px 18px;
#             font-size: 16px;
#             background-color: #0056b3;
#             color: #fff;
#             text-decoration: none;
#             border-radius: 5px;
#             margin-top: 15px;
#             box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
#           }}
#           .reset-button:hover {{
#             background-color: #007bff;
#           }}
#           .footer {{
#             margin-top: 20px;
#             font-size: 14px;
#             text-align: center;
#           }}
#         </style>
#       </head>
#       <body>
#         <div class="email-container">
#           <h2 style="text-align: center;">{subject}</h2>
#           <p>Hello,</p>
#           <p>We are excited to inform you that a new tenant has been created successfully. Below are the credentials:</p>
#           <p><strong>Username:</strong> {username}</p>
#           <p><strong>Password:</strong> {password}</p>
#           <p><strong>Backend URL:</strong> <a href="{backend_url}">{backend_url}</a></p>
#           <p><strong>Frontend URL:</strong> <a href="{frontend_url}">{frontend_url}</a></p>
#           <p>If you did not request this, please disregard this email. Otherwise, you can log in using the credentials above.</p>
#           <p class="footer">Thank you!</p>
#           <p class="footer">Best regards,<br>National Innovation Center, Nepal</p>
#         </div>
#       </body>
#     </html>
#     """

#     plain_message = (html_message)


#     send_mail(
#         subject,
#         plain_message,
#         settings.EMAIL_HOST_USER,
#         [user],
#         html_message=html_message,
#         fail_silently=False,
#     )