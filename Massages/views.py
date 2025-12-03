from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import EmailMessage
from .serializers import ContactMessageSerializer

class ContactMessageView(APIView):

    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)

        if serializer.is_valid():
            data = serializer.validated_data
            name = data['name']
            email = data['email']
            message = data['message']

            # Создаём письмо
            email_message = EmailMessage(
                subject=f"New Contact Message from {name}",
                body=message,
                from_email=email,               # ← пользователь как отправитель
                to=["abdullohchikkurbonov@gmail.com"],
                # to=["n.abdusalimova96@gmail.com"],      # ← кто получает письмо
                reply_to=[email],               # ← при ответе ты пишешь пользователю
            )

            email_message.send()  # отправка

            # serializer.save()  # сохраняем в БД (можно убрать)

            return Response({"message": "Message sent successfully"}, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)