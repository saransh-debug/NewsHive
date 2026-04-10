import redis
from rest_framework.response import Response
from rest_framework.exceptions import Throttled
import functools

client = redis.StrictRedis(host="localhost" , port=6379 , db=0 , decode_responses=True)

def rate_limit(max_requests:int , timeout_time:int):
    def decorator(func): # func passed here is the actual function that is being called
        @functools.wraps(func) # this is used to preserve the name and docstring of the original function
        def wrapper(self , request , *args, **kwargs): # gets called per api call 
            client_id = request.user.id if request.user.is_authenticated else request.META.get('REMOTE_ADDR') # fetches the user's address or if anonymous fetches its ip address as the rate limiting is done per ip or per endpoint
            client_path = request.path # fetches the endpoint of the api 
            client_key = f"rate_limit:{client_id}:{client_path}" # gives the output as ip_of_user/api/news
            
            curr_req = client.get(client_key) # gets the current count of the calls made to the api 
            
            if curr_req is None:
                client.set(client_key , 1 , ex=timeout_time) # sets the count to 1 
            elif int(curr_req)<max_requests:
                client.incr(client_key)
            else:
                retry_msg = client.ttl(client_key)
                
                raise Throttled(detail=f"Request limit exceeded try after :{retry_msg} seconds")
            return func(self ,request , *args, **kwargs)
        return wrapper
    return decorator

                