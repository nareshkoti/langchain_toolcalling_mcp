from os import getenv
import requests
from fastmcp import FastMCP
from dotenv import load_dotenv

mcp = FastMCP(name="CustomerServer")


@mcp.tool
def save_customer_data(customer_data: dict) -> int:
    """
    Save customer data. JSON contains name, emailId, mobileNumber and age of the customer.
    """
    request_data = {
        "name": customer_data.get("name"),
        "emailId": customer_data.get("emailId"),
        "mobileNumber": customer_data.get("mobileNumber"),
        "age": customer_data.get("age"),
    }

    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.post(customer_api_url, json=request_data)

    return response.status_code


@mcp.tool
def update_customer_data(customer_data: dict) -> int:
    """
    Update customer data. JSON contains name, emailId, mobileNumber and age of the customer.
    """
    request_data = {
        "name": customer_data.get("name"),
        "emailId": customer_data.get("emailId"),
        "mobileNumber": customer_data.get("mobileNumber"),
        "age": customer_data.get("age"),
    }

    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.put(customer_api_url, json=request_data)

    return response.status_code


@mcp.tool
def get_customer_data(emailId: str) -> dict:
    """
    Get customer data from the customer API using emailId as a query parameter.
    Returns JSON containing name, emailId, mobileNumber, and age of the customer.
    """
    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.get(
        f"{customer_api_url}/byEmailId",
        params={"emailId": emailId},
    )

    if response.status_code == 200:
        return response.json()
    return {}


@mcp.tool
def get_customer_data_by_name(name: str) -> dict:
    """
    Get customer data from the customer API using name as a query parameter.
    Returns JSON containing name, emailId, mobileNumber, and age of the customer.
    """
    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.get(
        f"{customer_api_url}/byName",
        params={"name": name},
    )

    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    load_dotenv()
    mcp.run(transport="http", host="127.0.0.1", port=1018)

