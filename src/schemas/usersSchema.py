from marshmallow import Schema, fields

class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    email = fields.String(required=True)
    userType = fields.String(dump_only=True)
    isRegistered = fields.Boolean(dump_only=True)
    createdAt = fields.DateTime(dump_only=True)
    updatedAt = fields.DateTime(dump_only=True)
    password = fields.String(required=True, load_only=True)



