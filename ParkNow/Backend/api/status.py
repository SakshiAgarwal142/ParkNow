from flask_restful import Resource
from flask import jsonify

class StatusResource(Resource):
    def get(self):
        return jsonify({
            "status": "ok",
            "version": "2.0",
            "message": "Vehicle Parking App is running smoothly 🚀"
        })