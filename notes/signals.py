#import logging
#from django.contrib.auth.signals import user_login_failed
#from django.dispatch import receiver

#security_logger = logging.getLogger('security')

#@receiver(user_login_failed)
#def log_failed_login(sender, credentials, request, **kwargs):
#    username = credentials.get('username', 'unknown')
#    ip = request.META.get('REMOTE_ADDR', 'unknown') if request else 'unknown'

#    security_logger.warning(
#        "Failed login attempt: username=%s IP=%s",
#        username,
#        ip
#    )