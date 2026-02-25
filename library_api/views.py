from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Library Management API is running",
        "endpoints": [
            "/register/",
            "/login/",
            "/books/",
            "/borrow/<id>/",
            "/return/<id>/",
            "/my-borrows/"
        ]
    })