%global tl_name numbersets
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2.0
Release:	%{tl_revision}.1
Summary:	Display number sets with customizable typefaces
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/numbersets
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/numbersets.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/numbersets.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package allows users to express mathematical concepts related to
sets of numbers using meaningful commands rather than relying on visual
representations. Key Features: Command to specify typefaces for number
sets. Interface for defining typeface rules. Interface for creating
commands that represent number sets. Several predefined presets for
common number sets.

