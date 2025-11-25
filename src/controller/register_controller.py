from werkzeug.utils import redirect

from src.controller.controller import Controller


class RegisterController(Controller):
    template_path = "register.html"

    def _process_POST(self, request):
        print(request.form)
        return redirect("/")
