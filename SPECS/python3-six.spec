Name:           python3-six
Version:        1.16.0
Release:        1%{?dist}
Summary:        Utilities for writing code that is compatible with Python 2 and 3
Summary(ru):    Утилиты для написания кода, совместимого с Python 2 и 3

License:        MIT
URL:            https://pypi.org/project/six
Source0:        https://files.pythonhosted.org/packages/source/s/six/six-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3

Provides:       python%{python3_version}dist(six)

%description
six is a Python compatibility library that provides utility functions for
writing code that runs on both Python 2 and Python 3 from a single code base.

%description -l ru
six — библиотека совместимости Python, предоставляющая набор утилит для
написания кода, который может выполняться как на Python 2, так и на Python 3 из
единой кодовой базы.

%prep
%autosetup -n six-%{version}

%build
%py3_build

%install
%py3_install
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.16.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
