# import requests
# from datetime import date
# from io import BytesIO
# from celery import shared_task
# from django.conf import settings
# from django_tenants.utils import schema_context
# from bme.task.models import Breakdown
# from bme.equipment.models import Lend
# from bme.tenant.models import CMS


# def generate_breakdown_pdf_html(breakdown_id, tenant):
#     with schema_context(tenant):
#         breakdown_obj = Breakdown.objects.get(id=breakdown_id)
#         task_obj = breakdown_obj.task_set
#         device_name = getattr(breakdown_obj.equipment, "device_name", "")
#         device_description = getattr(breakdown_obj.equipment, "device_description", "")
#         manufacturer = getattr(breakdown_obj.equipment, "manufacturer", "")
#         problem = getattr(breakdown_obj, "problem", "")
#         problem_type = getattr(task_obj, "problem_type", "")
#         initial_diagnosis = getattr(task_obj, "initial_diagnosis", "")
#         work_done = getattr(task_obj, "work_done", "")
#         if task_obj.spare_used:
#             spare_used = task_obj.spare_used
#             spare_used=', '.join(spare_used)
#         else:
#             spare_used=""
#         if task_obj.spare_need:
#             spare_need = task_obj.spare_need
#             spare_need=', '.join(spare_need)
#         else:
#             spare_need=""    
#         remarks = getattr(task_obj, "remarks", "")
#         hospital_name = CMS.objects.get(tenant__name=tenant).name
#         html_data = f"""
#         <!DOCTYPE html>
#         <html lang="en">
#         <head>
#         <meta charset="UTF-8">
#         <meta name="viewport" content="width=device-width, initial-scale=1.0">
#         <title>National Innovation Centre</title>
#         <style>
#             body {{
#                 font-family: Arial, sans-serif;
#                 margin: 5px;
#                 font-size: 12px;
#                 line-height: 1.2;
#             }}
#             .container {{
#                 max-width: 900px;
#                 margin: auto;
#                 padding: 30px;
#                 box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
#                 position: relative;
#             }}
#             .logo {{
#                 position: absolute;
#                 top: 30px;
#                 right: 60px;
#                 width: 200px;
#                 height: auto;
#             }}
#             .header, .footer {{
#                 text-align: center;
#                 margin: 90px;
#             }}
#             .table-light {{
#                 width: 90%;
#                 border-collapse: collapse;
#                 margin: auto;
#                 border: 1px solid #cac3c3f7;
#             }}
#             .table-light th {{
#                 border: 1px solid #cac3c3f7;
#                 padding-left: 10px;
#                 text-align: left;
#                 vertical-align: middle;
#                 width: 30%;
#             }}
#             .table-light td {{
#                 border: 1px solid #cac3c3f7;
#                 padding-left: 10px;
#                 text-align: left;
#                 vertical-align: middle;
#                 width: 70%;
#             }}
#             .table-dark {{
#                 width: 90%;
#                 border-collapse: collapse;
#                 margin: 40px auto;
#                 border: 1px solid black;
#             }}
#             .table-dark th, .table-dark td {{
#                 border: 1px solid black;
#                 padding: 5px;
#                 text-align: left;
#             }}
#             .section {{
#                 margin: 0px 0;
#             }}
#             .section-title {{
#                 font-weight: bold;
#                 text-decoration: underline;
#                 margin-bottom: 0px;
#             }}
#             .signature {{
#                 height: 80px;
#             }}
#             table + table {{
#                 margin-top: 50px;
#             }}
#             .table-problems {{
#                 width: 90%;
#                 border-collapse: collapse;
#                 margin: auto;
#                 border: 1px solid #cac3c3f7;
#             }}
#             .table-problems th {{
#                 border: 1px solid #cac3c3f7;
#                 padding-left: 10px;
#                 vertical-align: top;
#                 text-align: left;
#             }} 
#             .table-problems td {{
#                 border: 1px solid #cac3c3f7;
#                 padding-left: 10px;
#                 vertical-align: top;
#                 text-align:left ;
#                 height: 80px;
#             }}
#             .table-problems th:first-child, .table-problems td:first-child {{
#                 width: 70%;
#             }}
#             .table-problems th:last-child, .table-problems td:last-child {{
#                 width: 30%;
#             }}
#         </style>
#         </head>
#         <body>
#             <div class="container">
#                 <img src="https://nicnepal.org/static/media/images/NIC-logo.original.png" class="logo">
#              <div class="header">
#                 <h2></h2>
#             </div>
#             <table class="table-light">
#                 <tr><th>Date</th>
#                     <td>{date.today()}</td>
#                 </tr>
#                 <tr><th>Name of Hospital</th>
#                     <td>{hospital_name}</td>
#                 </tr>
#                 <tr><th>Department</th>
#                     <td>{breakdown_obj.equipment.department}</td>
#                 </tr>
#                 <tr><th>Equipment Description</th>
#                     <td>{device_name} {device_description}</td>
#                 </tr>
#                 <tr><th>Brand</th>
#                     <td>{manufacturer}</td>
#                 </tr>
#                 <tr><th>Model</th>
#                     <td>{breakdown_obj.equipment.model_number}</td>
#                 </tr>
#                 <tr><th>Serial No</th>
#                     <td>{breakdown_obj.equipment.serial_number}</td>
#                 </tr>
#             </table>

#             <table class="table-problems">
#                 <tr>
#                     <th>Problems:</th>
#                     <th>Type of Problem</th>
#                 </tr>
#                 <tr>
#                     <td>{problem}</td>
#                     <td>{problem_type}</td>
#                 </tr>
#             </table>

#             <table class="table-light">
#                 <tr><th>Initial Diagnosis</th><td></td></tr>
#                 <tr class="table-problems">
#                     <td colspan="2">{initial_diagnosis}</td>
#                 </tr>
#                 <tr><th>Spare Parts Used/Required</th><td></td></tr>
#                 <tr class="table-problems">
#                     <td colspan="2">{spare_used} <br> {spare_need}</td>
#                 </tr>
#                 <tr><th></th><td>&nbsp;</td></tr>
#                 <tr><th>Status after visit</th><td>{task_obj.status}</td></tr>
#                 <tr><th></th><td>&nbsp;</td></tr>
#                 <tr><th>Additional Requirements</th><td></td></tr>
#                 <tr><td colspan="2">&nbsp;</td></tr>
#                 <tr><th></th><td>&nbsp;</td></tr>
#                 <tr><th>Work Done</th><td></td></tr>
#                 <tr class="table-problems"><td colspan="2">{work_done}</td></tr>
#                 <tr><th>Remarks</th><td></td></tr>
#                 <tr class="table-problems"><td colspan="2">{remarks}</td></tr>
#         </table>

#         <table class="table-dark">
#             <tr><td>From NIC</td><td>Representative of the site</td></tr>
#             <tr><td><img src="https://i.ibb.co/hJYbCRCQ/signature.png" class="signature"></td><td class="signature"></td></tr>
#             <tr><td>Umesh Kirant</td><td></td></tr>
#             <tr><td>Biomedical Engineer</td><td></td></tr>
#             <tr><td>National Innovation Center</td>
#                 <td>{hospital_name}</td>
#             </tr>
#         </table>
#             </div>
#         </body>
#         </html>"""
#         return html_data

# def generate_lend_pdf_html(lend_id, tenant):
#     with schema_context(tenant):
#         lend_obj = Lend.objects.get(id=lend_id)
#         equipment = lend_obj.equipment
        
#         html_data = f"""
#         <!DOCTYPE html>
#         <html>
#         <head>
#         <title>Loan Equipment Form</title>
#         </head>
#         <body>
#         <h2>Loan Equipment Form</h2>

#         <form>
#         <div>
#         Department:<br>
#         <select name="department" required>
#             <option value="">--Select Department--</option>
#             <option value="Radiology">Radiology</option>
#             <option value="ICU">ICU</option>
#             <option value="Surgery">Surgery</option>
#             <option value="Emergency">Emergency</option>
#         </select>
#         </div><br>

#             <div>
#             Equipment Name:<br>
#             <input type="text" name="equipment_name" required>
#             </div><br>

#             <div>
#             Quantity:<br>
#             <input type="number" name="quantity" min="1" required>
#             </div><br>

#             <div>
#             Issued By:<br>
#             <input type="text" name="issued_by" required>
#             </div><br>

#             <div>
#             Date Issued:<br>
#             <input type="date" name="issued_date" required>
#             </div><br>

#             <div>
#             Expected Return Date:<br>
#             <input type="date" name="return_date">
#             </div><br>

#             <div>
#             Remarks:<br>
#             <textarea name="remarks" rows="3" cols="30"></textarea>
#             </div><br>

#             <div>
#             <button type="submit">Submit</button>
#             </div>
#         </form>
#         </body>
#         </html>"""
#         return html_data

        