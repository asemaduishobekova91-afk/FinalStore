from requests import delete

from .views import (UserProfileViewSet,CategoryListView,CategoryDetailView,
                    SubCategoryListView,SubCategoryDetailView,ProductListView,
                    ProductDetailView,ProductImageViewSet,
                    ReviewViewSet,RegisterView,CustomLoginView,LogoutView,
                    CartViewSet,CartItemViewSet,FavoriteViewSet,FavoriteItemViewSet)

from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'image', ProductImageViewSet)
router.register(r'review', ReviewViewSet)

urlpatterns = [
path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),

path('', include(router.urls)),
path('category/', CategoryListView.as_view(), name='category_list'),
path('category/<int:pk>/',CategoryDetailView.as_view(), name='category_detail'),
path('subcategory/', SubCategoryListView.as_view(), name='subcategory_List'),
path('subcategory/<int:pk>/', SubCategoryDetailView.as_view(), name='subcategory_Detail'),
path('product/', ProductListView.as_view(), name='product_List'),
path('product/<int:pk>/', ProductDetailView.as_view(), name='product_Detail'),
path('cart/', CartViewSet.as_view(), name='cart_detail'),
    path('cart_items/', CartItemViewSet.as_view({'get': 'list', 'post': 'create'})),
path('cart_items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'}))
]