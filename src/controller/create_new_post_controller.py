import uuid
from pathlib import Path

from flask import Request, redirect, url_for, session
from PIL import Image
from werkzeug.utils import secure_filename

from src.controller.controller import Controller
from src.data.post import Post
from src.enums.pages_enum import PagesEnum
from src.enums.sessions_enum import SessionsEnum
from src.utils.img_utils import has_image_extension


class CreateNewPostController(Controller):
    template_path = "create_new_post.html"

    # https://flask.palletsprojects.com/en/stable/patterns/fileuploads/
    def _process_POST(self, request: Request):
        file = request.files.get("image")
        filename = secure_filename(file.filename)
        description = request.form.get("description") or ""
        id = uuid.uuid4().hex

        image_valid = self.process_image(file, filename, id)
        if not image_valid:
            return self.get_template(error_message="Invalid image")

        post = Post.create(id, description, session[SessionsEnum.USER_ID])
        if not post:
            return self.get_template(error_message="Error")

        return redirect(url_for(PagesEnum.POST, id=id))

    def process_image(self, file, filename, id):
        if not has_image_extension(filename):
            return False

        # https://stackoverflow.com/questions/889333/how-to-check-if-a-file-is-a-valid-image-file
        try:
            img = Image.open(file.stream)
            img.verify()
            file.save(Path("..", "uploads", f"{id}{Path(filename).suffix}"))
        except Exception as e:
            print(e)
            return False

        return True
