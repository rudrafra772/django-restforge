from rest_framework import viewsets, mixins
from django_restforge.utils.helper.api.custom_response import data_response, error_response
from rest_framework import status

class BaseViewset(viewsets.ModelViewSet):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))

    def retrieve(self, request, *args, **kwargs):
        try:
            response = super(BaseViewset, self).retrieve(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
    def create(self, request, *args, **kwargs):
        try:
            response = super(BaseViewset, self).create(request, *args, **kwargs)
            return data_response(response.data, status_code=status.HTTP_201_CREATED)
        except Exception as e:
            return error_response(str(e))
        
    def update(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return data_response(serializer.data)
        except Exception as e:
            return error_response(str(e))
        
    def partial_update(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return data_response(serializer.data)
        except Exception as e:
            return error_response(str(e))
    
    def destroy(self, request, *args, **kwargs):
        try:
            response = super(BaseViewset, self).destroy(request, *args, **kwargs)
            return data_response()
        except Exception as e:
            return error_response(str(e))

class ReadOnlyViewset(mixins.ListModelMixin):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
class UpdateOnlyViewset(mixins.UpdateModelMixin):
    def update(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return data_response(serializer.data)
        except Exception as e:
            return error_response(str(e))

class ReadAndRetrieveOnlyViewset(mixins.ListModelMixin, mixins.RetrieveModelMixin):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
    def retrieve(self, request, *args, **kwargs):
        try:
            response = super(ReadAndRetrieveOnlyViewset, self).retrieve(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))

class ReadAndWriteViewset(mixins.ListModelMixin, mixins.CreateModelMixin):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
    def create(self, request, *args, **kwargs):
        try:
            response = super(ReadAndWriteViewset, self).create(request, *args, **kwargs)
            return data_response(response.data, status_code=status.HTTP_201_CREATED)
        except Exception as e:
            return error_response(str(e))

class ReadAndDeleteViewset(mixins.ListModelMixin, mixins.DestroyModelMixin):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
    def destroy(self, request, *args, **kwargs):
        try:
            response = super(ReadAndDeleteViewset, self).destroy(request, *args, **kwargs)
            return data_response()
        except Exception as e:
            return error_response(str(e))

class ReadWriteAndUpdateViewset(mixins.ListModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
    def create(self, request, *args, **kwargs):
        try:
            response = super(ReadWriteAndUpdateViewset, self).create(request, *args, **kwargs)
            return data_response(response.data, status_code=status.HTTP_201_CREATED)
        except Exception as e:
            return error_response(str(e))
        
    def update(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return data_response(serializer.data)
        except Exception as e:
            return error_response(str(e))

class ReadWriteAndDeleteViewset(mixins.ListModelMixin, mixins.CreateModelMixin, mixins.DestroyModelMixin):
    def list(self, request, *args, **kwargs):
        try:
            response = super().list(request, *args, **kwargs)
            return data_response(response.data)
        except Exception as e:
            return error_response(str(e))
        
    def create(self, request, *args, **kwargs):
        try:
            response = super(ReadWriteAndDeleteViewset, self).create(request, *args, **kwargs)
            return data_response(response.data, status_code=status.HTTP_201_CREATED)
        except Exception as e:
            return error_response(str(e))
    
    def destroy(self, request, *args, **kwargs):
        try:
            response = super(BaseViewset, self).destroy(request, *args, **kwargs)
            return data_response()
        except Exception as e:
            return error_response(str(e))