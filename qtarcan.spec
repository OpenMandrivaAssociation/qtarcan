%global commit e57076699641bfcc35a4f45368b8903f11d82a82

Name:		qtarcan
Version:	0.0.0~20261117
Release:	1
Source0:	https://codeberg.org/vimpostor/qtarcan/archive/%{commit}.tar.gz
Summary:	Qt Platform Abstraction module for arcan
URL:		https://codeberg.org/vimpostor/qtarcan
License:	GPL
Group:		System/Libraries
BuildSystem:	cmake
BuildOption:	-DQT_PLUGIN_PREFIX=%{_qtdir}/plugins/platforms
BuildRequires:	cmake(Qt6)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Gui)
BuildRequires:	cmake(Qt6OpenGL)
BuildRequires:	pkgconfig(arcan-shmif)
BuildRequires:	pkgconfig(arcan-shmif-ext)
BuildRequires:	pkgconfig(freetype2)
BuildRequires:	pkgconfig(gbm)
BuildRequires:	pkgconfig(libdrm)
Supplements:	(arcan and %{mklibname Qt6Gui})

%description
This plugin implements a Qt platform abstraction for Arcan.

%prep
%autosetup -p1 -n qtarcan

%files
%{_qtdir}/plugins/platforms/libqarcan.so
