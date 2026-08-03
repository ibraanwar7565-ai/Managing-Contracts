# Lab: Routes Request Response Cycle - Managing Contracts

## Overview

You are working for a company that manages contractors between two parties.
The data is sensitive, so this app exposes two routes: one for **contract**
information and one for **customer** information.

Two response codes are used in addition to the usual `200 OK`:

- **204 No Content** — a successful response that carries no body. It is used
  here to confirm that a customer exists *without* exposing any customer data.
- **404 Not Found** — the requested resource could not be found.

## Routes

### `GET /contract/<id>`

- If the contract exists: returns the contract text with a `200 OK`.
  - `GET /contract/1` → `"This contract is for John and building a shed"`
- If the contract does not exist: returns `404 Not Found`.

### `GET /customer/<customer_name>`

- If the customer exists: returns an empty body with `204 No Content`
  (confirms existence without revealing sensitive data).
  - `GET /customer/bob` → `204`, empty body
- If the customer does not exist: returns `404 Not Found`.

## Setup

```bash
pipenv install
pipenv shell
```

## Running the App

```bash
python server/app.py
```

The server runs on [http://localhost:5555](http://localhost:5555).

## Running the Tests

```bash
pytest -x
```

## Tools and Resources

- **Flask Quickstart**: https://flask.palletsprojects.com/en/stable/quickstart/
