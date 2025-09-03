from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate , login , logout
from rest_framework.permissions import IsAuthenticated #It means user is login
from .models import Room , Message , CustomUser
from .serializer import RoomSerializers , MessageSerializers


#We do class base work here not function base.In class base we inherit the apiview so we access the properties of post, put etc

class SignupAPI(APIView):
    def post(self, request):
        username = request.data.get('username') #('username') this is key name and it is parametrized method and we pass string in it
        email = request.data.get('email')
        password = request.data.get('password')
        
        if not username or not password:
            return Response({"ERROR": "YOU NOT ADD USERNAME AND PASSWORD"}, status=400)
        #add username not the password because it check that username exist or not
        if User.objects.filter(username=username).exists():
            return Response({"Message": "ALREADY USERNAME EXISTS"}, status=400)
        
        if User.objects.filter(email=email).exists():
            return Response({"Message": "ALREADY EMAIL EXISTS"}, status=400)
        #object means here that row, field, colum of table
        #User is by default table of django
        user = User.objects.create_user(username=username, password=password, email=email)
        #when anything created status is 201
        return Response({"Message": "Successfully User Created"}, status=201)
#  {
#             "username": "samiya",
#             "password": "12345"
#         } data is in this form 

#In authenticate donot add the email just add the username or password
class LoginAPI(APIView):
    #data is the box
    # data[
        # {
        #    "username" : 'samiya@gmail.com',
        #    "passwrod" : '123456' 
        # }
        # ].
    def post(self, request):
        username_or_email = request.data.get('username')
        password = request.data.get('password')
        
        #validations
        if not username_or_email or not password:
            return Response({"ERROR": "YOU NOT ADD USERNAME AND PASSWORD"}, status=400)
        # user_obj=[
        #     id, username, password, email, isactive
        # ]
        if '@' in username_or_email:
            user_obj = User.objects.get(email=username_or_email) #User is table, objects are all the rows of user table
            username = user_obj.username
        else:
            username = username_or_email
        
        user = authenticate(username=username , password=password) #In authenticate donot add the email
        if user is not None :
            login(request , user) #It will create a session and if remove the session id in cookies then we logout from that 
            #(request , user) here user is object not user table
            return Response({"Message": "Successfully User Login"}, status=200)
        return Response({"Error": "Invalid Credentials"}, status=400)
    
class LogoutAPI(APIView): #In logout, session id is created and if we log out the session id is remove
    permission_classes=[IsAuthenticated] #It tells the user that This api only hit if user is login
    def post(self,request):
        logout(request)
        return Response("Successfully logout",status=200)
    
#These apis give to frontend
class CheckLoginAPI(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            return Response({"Logged_in" : True})
        return Response({"Logged_in" : False})
    
class GetAllUserAPI(APIView):
    permission_classes=[IsAuthenticated]
    def get(self, request): #self has reference with object, request is http 
        user = User.objects.exclude(id=request.user.id).exclude(is_superuser=True) #(id=request.user.id) this is id of user which is login
        data = [{"id":u.id, "username":u.username} for u in user]
        return Response(data)
    
class CreatePrivateRoomAPI(APIView):
    #In CreatePrivateRoomAPI we create a room where the two people chat and their chat remains private and no other one can access this chat.
    #Flow:
    #Table
    # Name, Messages, Timestamp.
    permission_classes=[IsAuthenticated] #This add before the def: def post(self,request):
    def post(self,request): #self means that have class createprivateroom, request means http request
          
        other_user_id =  request.data.get('user_id')#data is list which has object in which we made request and get data and get the key of user id and store it i n object
        #the thing means we give in  request.data.get give this in body like other_user_id give in body
        if not other_user_id:
            return Response({"Error": "The user id is not found"}, status=400)
        # print(request.user.id)
        # print(other_user_id)
        users_id = sorted([request.user.id, other_user_id]) #sorted not work on the alphabets it just work on integers because sorted work in ascending order and on intgeres
        #Sorted just apply on id's not on username and gmail and give result in list.
        room_name = f"{users_id[0]}_{users_id[1]}" # room name is like this 1_2
        
        room, created = Room.objects.get_or_create(
            name = room_name ,
            defaults = {'created_by': request.user}
        )
        return Response({"room":{"id" : room.id, "room_name" : room.name}}, status=201)
    
class PostMessageAPI(APIView):
    permission_classes=[IsAuthenticated] #if user is not login than 403 which is unauthorized credentials not provided error come
    def post(self,request): #self means that all the objects that are made in class, self is reference and objects are the properties
        room_id = request.data.get('room_id') 
        text = request.data.get('text')
        
        if not room_id or not text:
            return Response({"Error" : "The room or text is not available"}, status=400)
        
        room = Room.objects.get(id=room_id) #id is that id which is in room table
        #not used get and create in same line becuase get from the room table and create from the message table
        data = Message.objects.create(room=room, sender=request.user, text=text) #here not room create but room id goes means get it,
        #text shows and in  sender add sender means just the username
        #serializer
        #when send data then not need of serializer but when get data and send in response then there is a need to make the serializer
        serializer = MessageSerializers(data)
        return Response(serializer.data)
    # {"Message" : "Send Successfully", "messagedata":serializer
        
class GetMessageAPI(APIView):
    permission_classes=[IsAuthenticated] #It means user is login 
    #To get the thing we have two method: one is write value, and other is query param
    def get(self, request, roomid): #roomid is the id of the room we want to get messages from
        if not roomid:
            return Response({"Error": "ID IS NOT GIVEN"}, status=400)
        message = Message.objects.filter(room=roomid).order_by('timestamp') #('-timestamp')
        serializer = MessageSerializers(message, many=True) #we get all the message of room so we use this many=True, It is used when we have more than one object
        return Response(serializer.data)        
        
        #http://127.0.0.1:8000/getmessage/7/ get like this
        
        
        
        
# class NewSignup_API(APIView):
#     def post(self, request):
#         username = request.data.get('username')
#         phone_number = request.data.get('phone_number')
#         password = request.data.get('password')
        
#         if not username or not password:
#             return Response({"Error" : "You not add username or password"}, status=400)
#         if User.objects.filter(username=username).exists():
#             return Response({"Message" : "Already username exist"}, status=200)
#         if User.objects.filter(phone_number=phone_number).exists():
#             return Response({"Message" : "Already phonenumber exist"}, status=200)
        
#         user = User.objects.create(username=username ,  password=password)
#         # user1 = CustomUser.objects.create(user=user, phone_number=phone_number)
#         CustomUser.objects.create(user=user, phone_number=phone_number)
#         return Response({"Message" : "User Created successfully"}, status=201)

#APIView: We inherit this because in child class we use the properties of this like post, get, put patch
class NewSignup_API(APIView):
    def post(self, request):
        username = request.data.get('username')
        phone_number = request.data.get('phone_number')
        password = request.data.get('password')
        
        if not username or not password:
            return Response({"Error": "You did not add username or password"}, status=400)
        
        # check username in User
        if User.objects.filter(username=username).exists():
            return Response({"Message": "Username already exists"}, status=200)
        # check phone number in CustomUser
        if CustomUser.objects.filter(phone_number=phone_number).exists():
            return Response({"Message": "Phone number already exists"}, status=200)
        # create user
        user = User.objects.create_user(username=username, password=password)  # use create_user (handles hashing)
        # create customuser profile
        CustomUser.objects.create(user=user, phone_number=phone_number)
        
        return Response({"Message": "User created successfully"}, status=201)

    
class NewLogin_API(APIView):
    def post(self, request):
        phone_number = request.data.get('phone_number')
        password = request.data.get('password')
        
        if not phone_number or not password:
             return Response({"Error" : "You not add phonenumber or password"}, status=400)
        if phone_number: 
            # user_obj = User.objects.get(phone_number = username_or_phonenumber)
            user_obj = CustomUser.objects.get(phone_number = phone_number)
            # user_obj=[
            #     user{
            #         username:sasa,
            #         password:sasa
            #     }
            #     ,phone_number
            # ]
            users = user_obj.user
            username = users.username
            user = authenticate(username=username, password=password)
        if user is not None :
            login(request , user) 
            return Response({"Message": "Successfully User Login"}, status=200)
        else:
            return Response({"Error": "Invalid Credentials"}, status=400)
        
        
        
        # {
        #     "username" : "sabah",
        #     "phone_number" : "3021029282",
        #     "password" : "123456"
        # }
        
class NEW_Getallusers(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        users = CustomUser.objects.exclude(user__id=request.user.id).exclude(user__is_superuser=True)
        data = [{"id": i.user.id, "phone_number": i.phone_number} for i in users]
        return Response(data)
    


class createprivateroom(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        other_user_id = request.data.get('user_id')
        if not other_user_id:
            return Response({"Error": "The id not found"}, status=400)
        
        user_id = sorted([request.user.id , other_user_id])
        room_name = f"{user_id[0]}_{user_id[1]}"
        room, created = Room.objects.get_or_create(
            name=room_name,
            defaults={"created_by": request.user}
        )
        return Response({"room":{"id" : room.id , "room_name": room.name}} , status=201)
                        
        