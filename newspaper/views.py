from datetime import timedelta

from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView,ListView,DetailView,CreateView

from newspaper.forms import ContactForm
from newspaper.models import Advertisement, Contact, OurTeam, Post, TimeStampModel
from django.utils import timezone
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

# Create your views here.

class SideBarMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['most_popular'] = Post.objects.filter(published_at__isnull=False,status="active").order_by("-views_count","-published_at")[:5]


        context['advertisement'] = Advertisement.objects.all().first()

        return context

class HomeView(SideBarMixin,TemplateView):
    template_name = "newsportal/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['breaking_news'] = Post.objects.filter(breaking_news=True,status="active",published_at__isnull=False).order_by("-views_count","-published_at")[:3]

        context['featured_post'] = Post.objects.filter(published_at__isnull=False,status='active').order_by("-views_count","-published_at").first()

        context['trending_news'] = Post.objects.filter(published_at__isnull=False,status="active").order_by("-views_count","-published_at")[:4]


        oneweekago = timezone.now() - timedelta(days=7)
        context['weekly_top_news'] = Post.objects.filter(published_at__isnull=False,status="active",published_at__gte=oneweekago).order_by("-published_at")[:5]


        return context
    

class PostListView(SideBarMixin,ListView):
    model = Post
    template_name = "newsportal/list/list.html"
    context_object_name = "posts"
    paginate_by = 2

    def get_queryset(self):
        return Post.objects.filter(published_at__isnull=False,status="active").order_by("-published_at")
    
    
class PostDetailView(SideBarMixin,DetailView):
    model = Post
    template_name = "newsportal/detail/detail.html"
    context_object_name = "post"

    def get_queryset(self):
        query = super().get_queryset()
        query = Post.objects.filter(published_at__isnull=False,status="active")
        return query
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        current_post = self.get_object()
        current_post.views_count += 1
        current_post.save()

        context['related_articles'] = Post.objects.filter(
            published_at__isnull=False,
            status="active",
            category = self.object.category

        ).exclude(id=self.object.id).order_by("-views_count","-published_at")[:2]
        return context
    
class AboutView(TemplateView):
    template_name = "newsportal/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mission'] = OurTeam.objects.all().order_by("-id").first()
        context['our_teams'] = OurTeam.objects.all()
        return context

class ContactView(SuccessMessageMixin,CreateView):
    model = Contact
    template_name = "newsportal/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("contact")
    success_message = "Your message has been sent successfully."

    def form_invalid(self, form):
        messages.error(
            self.request,
            "There was an errorsending your message.Please Check the form"
        )
        return super().form_invalid(form)


class PostByCategoryView(SideBarMixin,ListView):
    model = Post
    template_name = "newsportal/list/list.html"
    context_object_name = "posts"
    paginate_by = 1

    def get_queryset(self):
        query = super().get_queryset()
        query = query.filter(
        published_at__isnull=False,
        status = "active",
        category_id = self.kwargs['category_id']
        ).order_by("-published_at")
        return query

    
