from django.shortcuts import get_object_or_404, render
from post.models import Blog


def blog(request):
    blogs = Blog.objects.all().order_by('-created_at')
    context = {
        'blogs': blogs
    }
    return render(request, 'post/blog.html', context)


def blogdlt(request, id):
    blog = get_object_or_404(Blog, id=id)
    context = {
        'blog': blog
    }
    return render(request, 'post/blogdtl.html', context)
