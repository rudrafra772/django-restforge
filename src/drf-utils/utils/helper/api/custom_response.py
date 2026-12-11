from rest_framework import status
from rest_framework.response import Response

def error_response(message="An error occurred", errors=None, status=status.HTTP_400_BAD_REQUEST):
    """
    Custom function to generate an error response.

    Args:
        errors (dict): The error details.
        status_code (int): The HTTP status code for the response (default: 400).
        message (str): The message to be included in the response (default: "An error occurred").

    Returns:
        Response: The custom error response object.
    """
    # Flatten serializer errors (list of error messages without field names)
    error_list = {}
    if isinstance(errors, dict):
        for field, field_errors in errors.items():
            if isinstance(field_errors, list):
                for error in field_errors:
                    if field == "non_field_errors":
                        error_list = error
                    else:
                        error = f"{error}"
                        error_list = f"{field}: {error}"
    else:
        error_list = errors

    custom_response_data = {
        'success':False,
        'message': message,
        'errors': error_list if error_list else None
    }
    return Response(custom_response_data, status=status)


def data_response(data=None, message="Success", status_code=status.HTTP_200_OK):
    """
    Custom function to generate a data response.

    Args:
        data (dict): The data to be included in the response.
        status_code (int): The HTTP status code for the response (default: 200).
        message (str): The message to be included in the response (default: "Success").

    Returns:
        Response: The custom data response object.
    """
    custom_response_data = {
        'success':True,
        'message': message,
    }
    if data:
        custom_response_data['data'] = data
    else:
        custom_response_data['data'] = None
    return Response(custom_response_data, status=status_code)


def data_response_404(data=None, message="Not Found", status_code=status.HTTP_404_NOT_FOUND):
    """
    Custom function to generate a 404 data response.

    Args:
        data (dict): The data to be included in the response (optional).
        status_code (int): The HTTP status code for the response (default: 404).
        message (str): The message to be included in the response (default: "Not Found").

    Returns:
        Response: The custom 404 data response object.
    """
    custom_response_data = {
        'success': False,  # Indicates the request failed
        'message': message,
    }
    if data:
        custom_response_data['data'] = data
    else:
        custom_response_data['data'] = None  # Default message for no data
    return Response(custom_response_data, status=status_code)
