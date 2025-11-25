from flask import render_template, Request


class Controller:
    template_path = None

    def get_template(self, **params):
        return render_template(self.template_path, **params)

    def process_request(self, request: Request):
        match request.method:
            case "POST":
                return self._process_POST(request)
            case "GET":
                return self._process_GET(request)
        return None

    def _process_GET(self, request: Request):
        return self.get_template()

    def _process_POST(self, request: Request):
        pass
