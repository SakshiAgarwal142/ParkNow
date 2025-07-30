from flask_restful import Api
# from Backend import api
from api.auth import SignupResource, LoginResource, LogoutResource
from api.user import UserInfo, AdminStatsResource, UserStatsResource
from api.parking import ParkingLotResource, ParkingSpotResource, ParkingSpotListResource
from api.reservation import AvailableLots, AutoReserveSpot, ReservationBySpotResource, ReserveSpotResource, ReleaseSpotResource, UserReservationHistory, AllReservationsAdmin
from api.status import StatusResource
from api.export import ExportResource, ExportAllReservations

def register_routes(app):
    api = Api(app)
    api.add_resource(SignupResource, '/api/signup')
    api.add_resource(LoginResource, '/api/login')
    api.add_resource(LogoutResource, '/api/logout')
    api.add_resource(UserInfo, '/api/user_info')
    api.add_resource(ParkingLotResource, '/api/parking_lot')
    api.add_resource(ParkingSpotListResource, '/api/parking_spot/<int:lot_id>')
    api.add_resource(ParkingSpotResource, '/api/parking_spot/<int:spot_id>')
    api.add_resource(AvailableLots, '/api/reserve_spot')
    api.add_resource(AutoReserveSpot, '/api/reservations/auto')
    api.add_resource(UserReservationHistory, '/api/my_reservations/<int:user_id>')
    api.add_resource(ReleaseSpotResource, '/api/release_spot/<int:spot_id>')
 

    api.add_resource(ReservationBySpotResource, '/api/reservation/spot/<int:spot_id>')
    api.add_resource(ReserveSpotResource, '/api/reservations')
    api.add_resource(StatusResource, '/api/status')
     
    api.add_resource(AllReservationsAdmin, '/api/all_reservations')
    api.add_resource(AdminStatsResource, '/api/stat_page/admin')
    api.add_resource(UserStatsResource, '/api/stat_page/user')
    api.add_resource(ExportResource, '/exportcsv/<int:user_id>')
    api.add_resource(ExportAllReservations, '/exportcsv/admin')


# from api.auth import SignupResource, LoginResource, Logout
# from api.user import UserInfo, StatPage
# from api.lot import ParkingLotResource
# from api.spot import ParkingSpotResource
# from api.reservation import ReservationBySpotResource
# from api.status import StatusResource
# from api.export import ExportResource

# def register_routes(api):
#     api.add_resource(SignupResource, '/api/v1/signup')
#     api.add_resource(LoginResource, '/api/v1/login')
#     api.add_resource(Logout, '/api/v1/logout')
#     api.add_resource(UserInfo, '/api/v1/user_info')
#     api.add_resource(ParkingLotResource, '/api/v1/parking_lot')
#     api.add_resource(ParkingSpotResource, '/api/v1/parking_spot/<int:lot_id>')
#     api.add_resource(ReservationBySpotResource, '/api/v1/reservation/spot/<int:spot_id>')
#     api.add_resource(ExportResource, '/api/v1/exportcsv/<int:user_id>')
#     api.add_resource(StatusResource, '/api/v1/status')
#     api.add_resource(StatPage, '/api/v1/stat')
