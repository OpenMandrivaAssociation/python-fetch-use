Name:		python-fetch-use
Version:	0.4.0
Release:	1
Summary:	Python client for the Browser Use fetch service
License:	MIT
Group:		Development/Python
URL:		https://github.com/browser-use/fetch-use
Source0:	https://files.pythonhosted.org/packages/source/f/fetch-use/fetch_use-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:	python
BuildArch:	noarch
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(hatchling)

%description
fetch-use is a small HTTP client for the Browser Use fetch service.
browser-harness imports it when a page fetch goes through that service.
The upstream sdist declares the MIT license and does not ship a
LICENSE file.

%files
%doc README.md
%{python_sitelib}/fetch_use
%{python_sitelib}/fetch_use-%{version}.dist-info
