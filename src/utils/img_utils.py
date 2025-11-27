ALLOWED_EXTENSIONS = ["png", "jpg", "jpeg", "gif", "webp"]
ALLOWED_MIMETYPES = ["image/png", "image/jpeg", "image/gif", "image/webp"]


def has_image_extension(filename):
    return filename.lower().split(".")[-1] in ALLOWED_EXTENSIONS


def has_image_mimetype(mimetype):
    return mimetype in ALLOWED_MIMETYPES
