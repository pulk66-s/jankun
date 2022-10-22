from flask import jsonify

class JSON:

    def parse(data):
        res = jsonify(data)
        return res