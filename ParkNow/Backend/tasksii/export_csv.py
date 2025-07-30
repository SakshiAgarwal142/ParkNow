# from model import Reservation
# import csv
# from io import StringIO
# from celery_app import celery  # ✅


# @celery.task
# def export_categories_details_as_csv(user_id):
#     reservations = Reservation.query.filter_by(user_id=user_id).all()
#     output = StringIO()
#     writer = csv.writer(output)
#     writer.writerow(['ID', 'Spot ID', 'Vehicle No', 'Timestamp', 'Cost', 'Status'])

#     for res in reservations:
#         writer.writerow([
#             res.id,
#             res.spot_id,
#             res.vehicle_number,
#             res.parking_timestamp.strftime('%Y-%m-%d %H:%M:%S'),
#             res.parking_cost,
#             res.status
#         ])

#     return output.getvalue()

