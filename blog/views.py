from django.shortcuts import render
import random

# Sample data
blogs = [
    "Web development is an ever-evolving field that requires constant learning and adaptation. The key to success is staying curious and embracing new technologies while mastering the fundamentals.",
    "Building user-friendly interfaces is more than just aesthetics - it's about creating intuitive experiences that make technology accessible to everyone. Every design decision should have purpose.",
    "The importance of clean code cannot be overstated. Writing maintainable, well-documented code is a gift to your future self and your fellow developers.",
    "User experience is at the heart of modern web development. Creating intuitive and accessible interfaces ensures that our applications serve all users effectively.",
    "Continuous learning is the cornerstone of a successful development career. Each project brings new challenges and opportunities to grow."
]

images = [
    'blog/images/photo-1559028012-481c04fa702d.avif',
    'blog/images/premium_photo-1661877737564-3dfd7282efcb.avif',
    'blog/images/premium_photo-1685086785054-d047cdc0e525.avif',
    'blog/images/IMG-20241122-WA0017.jpg',
    'blog/images/IMG-20241122-WA0018.jpg'
]

def blog(request):
    random_blog = random.choice(blogs)
    random_image = random.choice(images)
    context = {
        'blog': random_blog,
        'blog_image': random_image
    }
    return render(request, 'blog/blog.html', context)

def show_all(request):
    context = {
        'blogs': blogs,
        'images': images
    }
    return render(request, 'blog/show_all.html', context)

def about(request):
    return render(request, 'blog/about.html')
