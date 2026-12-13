Name:           fmt
Version:        12.2.1
Release:        1
Summary:        A modern formatting library for C++
License:        MIT
URL:            https://github.com/fmtlib/fmt
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig

%description
{fmt} is an open-source formatting library providing a fast and safe
alternative to C stdio and C++ iostreams.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains header files, CMake package
configuration, pkg-config metadata, and linker symlinks for developing
applications that use %{name}.

%prep
%autosetup -n %{name}-%{version}

%build
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_lib} \
    -DBUILD_SHARED_LIBS=ON \
    -DFMT_TEST=OFF \
    -DFMT_DOC=OFF \
    -DFMT_INSTALL=ON \
    -DFMT_MODULE=OFF
%make_build

%install
%make_install
if [ ! -f LICENSE ] && [ -f "%{_sourcedir}/../LICENSE" ]; then
    cp -p "%{_sourcedir}/../LICENSE" LICENSE
fi

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%license LICENSE
%{_libdir}/libfmt.so.12*
%{_libdir}/libfmt-c.so.12*

%files devel
%{_includedir}/fmt/
%{_libdir}/libfmt.so
%{_libdir}/libfmt-c.so
%{_libdir}/cmake/fmt/
%{_libdir}/pkgconfig/fmt.pc
%{_libdir}/pkgconfig/fmt-c.pc

%changelog
* Sun Dec 13 2026 Packager <kan-ibal@users.noreply.github.com> - 12.2.1-1
- Initial Sailfish OS package for fmt 12.2.1 (armv7hl and aarch64)
