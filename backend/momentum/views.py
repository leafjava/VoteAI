from django.shortcuts import render
from rest_framework.decorators import api_view
from django.http import JsonResponse

@api_view(['GET','POST'])
def chatView(request):

  if request.method == 'GET':
    # 返回一个简单的响应
    # return createJpgDetail(request)
    return JsonResponse({'image_url': 'image_url'},status=201)
  elif request.method == 'POST':
    # # 获取 POST 请求中的数据
    # return createJpgDetail(request)
    return JsonResponse({'image_url': 'image_url'},status=201)