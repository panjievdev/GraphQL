import graphene
from graphene import Mutation
from graphene_django import DjangoObjectType

from .models import Author, Post, Category, User, Products, Order


class PostType(DjangoObjectType):
    class Meta:
        model = Post
        fields = "__all__"


class AuthorType(DjangoObjectType):
    class Meta:
        model = Author
        fields = "__all__"


class UserType(DjangoObjectType):
    class Meta:
        model = User
        fields = "__all__"


class ProductType(DjangoObjectType):
    class Meta:
        model = Products
        fields = "__all__"


class OrderType(DjangoObjectType):
    class Meta:
        model = Order
        fields = "__all__"



class CategoryType(DjangoObjectType):
    class Meta:
        model = Category
        fields = "__all__"



class CreatePost(Mutation):
    class Arguments:
        title = graphene.String(required=True)
        content = graphene.String(required=True)
        author_id = graphene.ID(required=True)

    post = graphene.Field(PostType)

    def mutate(self, info, title, content, author_id):

        author = Author.objects.get(pk=author_id)
        post = Post(title=title, content=content, author=author)
        post.save()
        return CreatePost(post=post)


class UpdatePost(Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        title = graphene.String()
        content = graphene.String()

    post = graphene.Field(PostType)

    def mutate(self, info, id, title=None, content=None):

        try:
            post = Post.objects.get(pk=id)
        except Post.DoesNotExist:
            raise Exception("Post not found")

        if title is not None:
            post.title = title
        if content is not None:
            post.content = content

        post.save()
        return UpdatePost(post=post)


class DeletePost(Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):

        try:
            post = Post.objects.get(pk=id)
        except Post.DoesNotExist:
            raise Exception("Post not found")

        post.delete()
        return DeletePost(success=True)


class UserCreate(Mutation):
    class Arguments:
        first_name = graphene.String(required=True)
        last_name = graphene.String(required=True)
        age = graphene.Int(required=True)
        phone_number = graphene.String(required=True)

    user = graphene.Field(PostType)

    def mutate(self, info, first_name, last_name, age, phone_number):
        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            age=age,
            phone_number=phone_number,
        )
        return UserCreate(user=user)



class UserUpdate(Mutation):
    class Arguments:
        id  = graphene.ID(required=True)
        first_name = graphene.String()
        last_name = graphene.String()
        age = graphene.Int()
        phone_number = graphene.String()

    user = graphene.Field(UserType)

    def mutate(self, info, id, **kwargs):

        try:
            user = User.objects.get(pk=id)
        except User.DoesNotExist:
            raise Exception("User not found")

        for attr, value in kwargs.items():
            setattr(user, attr, value)


        user.save()
        return UpdatePost(user=user)


class UserDelete(Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):

        try:
            user = User.objects.get(pk=id)
        except User.DoesNotExist:
            raise Exception("User not found")

        user.delete()
        return UserDelete(success=True)


class CreateProduct(Mutation):
    class Arguments:
        name = graphene.String(required=True)
        quantity = graphene.Int(required=True)
        image = graphene.String(required=True)

    product = graphene.Field(PostType)

    def mutate(self, info, name, quantity, image=None):
        product = Category.objects.create(name=name, quantity=quantity, image=image)
        product.save()
        return CreateProduct(product=product)


class CreateOrder(Mutation):
    class Arguments:
        user_id = graphene.ID(required=True)
        product_id = graphene.ID(required=True)
        quantity = graphene.Int(required=True)

    order = graphene.Field(PostType)

    def mutate(self, info, user_id, product_id, quantity):
        order = Category.objects.create(user_id=user_id, product_id=product_id, quantity=quantity)
        return CreateProduct(order=order)


class DeleteOrder(Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        try:
            order = Order.objects.get(pk=id)
            order.delete()
            return DeleteOrder(success=True)
        except Order.DoesNotExist:
            return DeleteOrder(success=False)


class CreateCategory(Mutation):
    class Arguments:
        name = graphene.String(required=True)

    category = graphene.Field(PostType)

    def mutate(self, info, name):
        category = Category.objects.create(name=name)
        return CreateCategory(category=category)

class Query(graphene.ObjectType):
    posts = graphene.List(PostType)
    authors = graphene.List(AuthorType)
    categories = graphene.List(CategoryType)

    def resolve_products(self, info, name=None, quantity_lte=None, quantity_gte=None):
        qs = Products.objects.all()
        if name:
            qs = qs.filter(name__icontains=name)
        if quantity_lte is not None:
            qs = qs.filter(quantity__lte=quantity_lte)
        if quantity_gte is not None:
            qs = qs.filter(quantity__gte=quantity_gte)
        return qs


    def resolve_categories(self, info):
        return Category.objects.all()

    def resolve_posts(self, info):

        return Post.objects.all()

    def resolve_authors(self, info):
        return Author.objects.all()


class Mutation(graphene.ObjectType):
    create_post = CreatePost.Field()
    update_post = UpdatePost.Field()
    delete_post = DeletePost.Field()
    create_category = CreateCategory.Field()
    create_product = CreateProduct.Field()

    create_user = UserCreate.Field()
    update_user = UserUpdate.Field()
    delete_user = UserDelete.Field()

    create_order = CreateOrder.Field()
    delete_order = DeleteOrder.Field()



schema = graphene.Schema(query=Query, mutation=Mutation)