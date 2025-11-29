#
# Conditional build:
%bcond_without	doc	# API documentation
%bcond_without	tests	# unit tests

Summary:	Facilities for working with VCS repositories
Summary(pl.UTF-8):	Udogodnienia do pracy z repozytoriami VCS
Name:		python3-jaraco.vcs
Version:	2.4.1
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/jaraco-vcs/
Source0:	https://files.pythonhosted.org/packages/source/j/jaraco-vcs/jaraco_vcs-%{version}.tar.gz
# Source0-md5:	c1816b4b296e91f90a2ec632ac72b362
URL:		https://pypi.org/project/jaraco.vcs/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-setuptools >= 1:61.2
BuildRequires:	python3-setuptools_scm >= 3.4.1
%if %{with tests}
BuildRequires:	git-core
BuildRequires:	python3-dateutil
BuildRequires:	python3-jaraco.classes
BuildRequires:	python3-jaraco.path >= 3.2.0
BuildRequires:	python3-jaraco.versioning
BuildRequires:	python3-more_itertools
BuildRequires:	python3-packaging
BuildRequires:	python3-pygments
BuildRequires:	python3-pytest >= 6
BuildRequires:	python3-pytest-home
BuildRequires:	python3-tempora
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-furo
BuildRequires:	python3-jaraco.packaging >= 9.3
BuildRequires:	python3-rst.linker >= 1.9
#BuildRequires:	python3-sphinx-lint
BuildRequires:	sphinx-pdg-3 >= 3.5
%endif
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
jaraco.vcs provides classes for inspecting and working with
repositories in the Mercurial and Git version control systems (VCS).

The classes provided are designed to use subprocess invocation to
leverage the command-line interfaces of the VCS tools "hg" and "git".
An in-process Repo for Mercurial exists but has been disabled due to
issues that arise when run in certain environments (namely setuptools
sandboxing).

%description -l pl.UTF-8
jaraco.vcs udostępnia klasy do badania i pracy z repozytoriami w
systemach kontroli wersji Mercurial i Git (VCS).

Dostarczone klasy zostały zaprojektowane, aby używać podprocesów
wykorzystujących interfejs linii poleceń narzędzi VCS "hg" i "git".
Obsługa repozytorium Mercurial wewnątrz procesu istnieje, ale została
wyłączona ze względu na problemy z uruchamianiem w pewnym środowisku
(w szczególności piaskownicach setuptools).

%package apidocs
Summary:	API documentation for Python jaraco.vcs module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona jaraco.vcs
Group:		Documentation

%description apidocs
API documentation for Python jaraco.vcs module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona jaraco.vcs.

%prep
%setup -q -n jaraco_vcs-%{version}

%build
%py3_build_pyproject

%if %{with tests}
# TestRelativePaths has two failures (too old hg?); disable whole test_merucial not to require hg
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=jaraco.vcs.fixtures,pytest_home.fixtures \
%{__python3} -m pytest tests -k 'not test_mercurial'
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
sphinx-build-3 -b html docs docs/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE NEWS.rst README.rst
%{py3_sitescriptdir}/jaraco/vcs
%{py3_sitescriptdir}/jaraco_vcs-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_static,*.html,*.js}
%endif
