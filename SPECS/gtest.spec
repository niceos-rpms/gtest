Name:           gtest
Version:        1.15.2
Release:        1%{?dist}
Summary:        GoogleTest C++ unit testing framework
Summary(ru):    GoogleTest — фреймворк модульного тестирования для C++
License:        Apache-2.0
URL:            https://github.com/google/googletest
Source0:        https://github.com/google/googletest/releases/download/v%{version}/googletest-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc

%description
GoogleTest (gtest) is a C++ framework for writing and running unit tests. It provides a
rich set of assertions, test discovery, fixtures, parameterized tests, and integration
features to help keep tests readable and maintainable.

%description -l ru
GoogleTest (gtest) — фреймворк для написания и запуска модульных тестов на C++.
Он предоставляет широкий набор проверок (assertions), поддержку fixtures,
параметризованных тестов и другие возможности, упрощающие поддержку тестовой базы.

%package devel
Summary:        Development and testing files for GoogleTest
Summary(ru):    Файлы для разработки и тестирования с GoogleTest
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains headers, CMake/pkg-config metadata and libraries
needed to build software using GoogleTest.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы, метаданные CMake/pkg-config и
библиотеки, необходимые для сборки программ с использованием GoogleTest.

%package -n gmock
Summary:        Google Mock framework for C++ unit tests
Summary(ru):    Google Mock — фреймворк мок-объектов для модульных тестов C++
Requires:       %{name} = %{version}-%{release}

%description -n gmock
Google Mock (gmock) is a C++ framework for writing and using mock classes. It is part of
the GoogleTest project and helps isolate dependencies in unit tests.

%description -l ru -n gmock
Google Mock (gmock) — библиотека для создания и использования mock-объектов в C++,
входящая в состав проекта GoogleTest и помогающая изолировать зависимости в тестах.

%package -n gmock-devel
Summary:        Development files for Google Mock
Summary(ru):    Файлы для разработки для Google Mock
Requires:       gmock = %{version}-%{release}

%description -n gmock-devel
The gmock-devel package contains headers, metadata and libraries needed to build
software using Google Mock.

%description -l ru -n gmock-devel
Пакет gmock-devel содержит заголовочные файлы, метаданные и библиотеки, необходимые
для сборки программ с использованием Google Mock.

%prep
%autosetup -p1 -n googletest-%{version}

%build
%cmake \
    -DBUILD_SHARED_LIBS=OFF \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir}
%cmake_build

%cmake \
    -DBUILD_SHARED_LIBS=ON \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir}
%cmake_build

%install
%cmake_install

# RU: Перемещение статических библиотек и установка прав — сохраняем исходную схему.
# EN: Move static libraries and set permissions — keep the original scheme.
mv %{__cmake_builddir}/lib/*.a %{buildroot}%{_libdir}
chmod 0644 %{buildroot}%{_libdir}/*.a

install -vdm 0755 %{buildroot}%{_usrsrc}/gtest/src/
install -vdm 0755 %{buildroot}%{_usrsrc}/gmock/src/
cp googletest/src/*  %{buildroot}%{_usrsrc}/gtest/src/
cp googlemock/src/*  %{buildroot}%{_usrsrc}/gmock/src/

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post -n gmock -p /sbin/ldconfig
%postun -n gmock -p /sbin/ldconfig

%files
%license LICENSE
%attr(0755,root,root) %{_libdir}/libgtest.so.*
%attr(0755,root,root) %{_libdir}/libgtest_main.so.*

%files -n gmock
%license LICENSE
%attr(0755,root,root) %{_libdir}/libgmock.so.*
%attr(0755,root,root) %{_libdir}/libgmock_main.so.*

%files -n %{name}-devel
%defattr(-,root,root)
%{_includedir}/gtest/*
%{_usrsrc}/gtest/
%{_libdir}/cmake/GTest/*.cmake
%{_libdir}/pkgconfig/*.pc
%{_libdir}/libgtest.so
%{_libdir}/libgtest_main.so
%{_libdir}/libgtest.a
%{_libdir}/libgtest_main.a

%files -n gmock-devel
%defattr(-,root,root)
%{_includedir}/gmock/*
%{_usrsrc}/gmock/
%{_libdir}/libgmock.so
%{_libdir}/libgmock_main.so
%{_libdir}/libgmock.a
%{_libdir}/libgmock_main.a

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 1.15.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
