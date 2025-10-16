import json
import sys
import requests


def currency_finder():
    '''
        This is the main function
    '''
    currency_name = input(
        "Please enter the currency code to find its Exchange rate in EURO: ")
    result = get_currency(currency_name.lower().strip())
    country = currency_country(currency_name.lower().strip())
    if result == None:
        sys.exit("Please enter the correct Currency code")
    else:
        print(f"EURO = {result: .2F} {country}")


def get_currency(currency):
    '''
        This function check the rate of the given currency
    '''
    url = (
        "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/eur.json")
    response = requests.get(url, timeout=10)
    response1 = response.json()
    data = response1["eur"]
    return data.get(currency)


def currency_country(country):
    '''
        This function return the name of the country for the given currency code
    '''
    url1 = (
        "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies.json")
    country_name = requests.get(url1, timeout=10)
    country_name = country_name.json()
    return country_name.get(country, "N/A Country")


currency_finder()
