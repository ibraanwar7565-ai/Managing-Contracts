#!/usr/bin/env python3

from flask import Flask, make_response

app = Flask(__name__)

# Contract data keyed by contract id. In a real application this would
# come from a database; here we mock it so we can focus on the
# request/response cycle.
contracts = {
    1: 'This contract is for John and building a shed',
}

# Customer names we recognize. We never expose customer data over the
# wire, so this is intentionally just a list of names to check against.
customers = ['bob']


@app.route('/contract/<int:id>')
def contract(id):
    # If the contract exists, send its details back with a 200 OK.
    if id in contracts:
        return make_response(contracts[id], 200)
    # Otherwise the contract could not be found, so respond with 404.
    return make_response('Contract not found', 404)


@app.route('/customer/<string:customer_name>')
def customer(customer_name):
    # Customer data is sensitive, so when the customer exists we only
    # confirm it with a 204 No Content (successful, but no body sent).
    if customer_name in customers:
        return make_response('', 204)
    # If the customer is unknown, respond with 404 Not Found.
    return make_response('Customer not found', 404)


if __name__ == '__main__':
    app.run(port=5555, debug=True)
