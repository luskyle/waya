import os

if os.name == 'posix':
    os.system('sudo pip uninstall waya -y')
    os.system('python3 setup.py bdist_wheel')
    os.system('sudo pip install dist/waya-1.0-py3-none-any.whl')
    os.system('rm -rf ./build ./waya.egg-info ./waya/waya.egg-info ./dist')
elif os.name == 'nt':
    import shutil
    os.system('pip uninstall waya -y')
    os.system('python setup.py bdist_wheel')
    os.system('pip install dist/waya-1.0-py3-none-any.whl')
    shutil.rmtree('./build')
    shutil.rmtree('./waya.egg-info')
    shutil.rmtree('./dist')