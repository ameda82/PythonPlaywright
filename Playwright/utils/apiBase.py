from playwright.sync_api import Playwright, APIRequestContext

orderPayload = {"orders":[{"country":"India","productOrderedId":"6960eae1c941646b7a8b3ed3"}]}
class APIUtils:

    #Getting the token
    def tokenGenarate(self,playwright: Playwright,user_credentials):
        user_email =user_credentials['userEmail']
        user_password= user_credentials['userPassword']
        APIBaseRequestContext=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response =APIBaseRequestContext .post("/api/ecom/auth/login",
                                    data={"userEmail":user_email,"userPassword":'userPassword'})
        assert response.ok
        print(response.json())
        responseBody =response.json()
        return responseBody["token"]

    def createOrder(self, playwright: Playwright,user_credentials):
        token = self.tokenGenarate(playwright,user_credentials)
        APIBaseRequestContext = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = APIBaseRequestContext.post(
            url="/api/ecom/order/create-order",
            data=orderPayload,
            headers={
                "Authorization": token,
                "Content-Type": "application/json"
            }
        )

        print(response.json())
        response_body =response.json()
        orderId=response_body["orders"][0]
        return orderId


