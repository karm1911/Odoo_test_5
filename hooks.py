import logging


_logger = logging.getLogger(__name__)


def pre_init_hook(env):
    """
    pre_init_hook(env)
    :param env: plugin environment
    """
    _logger.info("Pre-init hook: Module is being installed")
    # Setting a config parameter to mark the start of installation
    env['ir.config_parameter'].set_param('teacher_api.install_start', 'True')


def post_init_hook(env):
    """
    post_init_hook(env)
    :param env: plugin environment
    """
    _logger.info("Post-init hook: Module installed successfully")
    # Setting a config parameter to mark the end of installation
    env['ir.config_parameter'].set_param('teacher_api.install_success', 'True')
