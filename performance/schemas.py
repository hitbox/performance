from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field

from .models import Flight
from .models import Report

class FlightSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Flight
        include_relationships = False

    origin_departure_actual_datetime = auto_field(allow_none=True)

    origin_departure_actual_time = auto_field(allow_none=True)

    destination_arrival_actual_date  = auto_field(allow_none=True)

    destination_arrival_actual_time = auto_field(allow_none=True)


class ReportSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Report
