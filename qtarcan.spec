Name:		qtarcan
Version:	0.0.0~20260108
Release:	1
Source0:	https://codeberg.org/vimpostor/qtarcan/archive/master.tar.gz
Summary:	Qt Platform Abstraction module for arcan
URL:		https://codeberg.org/vimpostor/qtarcan
License:	GPL
Group:		System/Libraries
BuildSystem:	cmake
BuildOption:	-DQT_PLUGIN_PREFIX=%{_qtdir}/plugins/platforms
BuildRequires:	pkgconfig(arcan-shmif)
BuildRequires:	pkgconfig(arcan-shmif-ext)

%description
This plugin implements a Qt platform abstraction for Arcan.

%files
%{_qtdir}/plugins/platforms/libqarcan.so
