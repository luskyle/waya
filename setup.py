from setuptools import setup,find_packages

setup(name='waya',
      version='1.0',
      author='zhanhui.lu',
      author_email='luzhanhui@boe.com.cn',
      description='waya，用于解决项目与版本间的管理难题。',
      py_modules=['waya', 'interface'],
      packages=['waya', 'waya.common', 'waya.core', 'waya.core.project', 'waya.core.tree', 'waya.data'],
      install_requires=['hash_calc>=1.1.0',
                        'alive_progress>=3.1.1',
                        'prompt_toolkit>=3.0.38',
                        'click>=8.1.3',
                        'pygtrie>=2.5.0',
                        'pycryptodome>=3.17',
                        'rich>=13.7.0',
                        'zstd>=1.5.5.1'
                        ],
      entry_points={
      'console_scripts': [
            'waya = waya.waya:main'
        ]
      }
)
