from organizations.models import Organization


class TenantMiddleware:

    def __init__(self, get_response):

        self.get_response = get_response

    def __call__(self, request):
        print("Tenant Middleware Running")
        print(request.headers.get("X-Organization-Domain"))

        domain = request.headers.get(
            "X-Organization-Domain"
        )

        request.organization = None

        if domain:

            try:

                organization = Organization.objects.get(
                    domain=domain,
                    is_active=True
                )
                
                request.organization = organization
                print(request.organization)

            except Organization.DoesNotExist:
                pass

        response = self.get_response(request)

        return response