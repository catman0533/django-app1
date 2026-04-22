from django.shortcuts import render
from django.core.files.uploadedfile import UploadedFile


def handle_file_upload(request):
    if request.method == "POST" and request.FILES.get("myfile"):
        myfile: UploadedFile = request.FILES["myfile"]

        # Ограничение 1 МБ (1024 * 1024 байт)
        max_size = 1 * 1024 * 1024

        if myfile.size > max_size:
            return render(request, "requestdataapp/file-upload.html", {"error": "Файл слишком велик! Максимум 1МБ."})

        return render(request, "requestdataapp/file-upload.html", {"success": f"Файл {myfile.name} успешно загружен!"})

    return render(request, "requestdataapp/file-upload.html")

