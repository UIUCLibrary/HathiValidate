"""Manage file manifests."""

import collections
import os

PackageManifest = \
    collections.namedtuple("PackageManifest", ("source", "item_types"))


class PackageManifestDirector:
    """Director class for building package manifests."""

    def __init__(self) -> None:
        """Create new PackageManifestDirector object."""
        self._packages: list[PackageManifestBuilder] = []

    def build_manifest(self) -> list["PackageManifestBuilder"]:
        """Construct a manifest."""
        return self._packages

    def add_package(self, path: str) -> "PackageManifestBuilder":
        """Add package to the manifest.

        Args:
            path: file path to package

        """
        package = PackageManifestBuilder(path)
        self._packages.append(package)
        return package


class PackageManifestBuilder:
    """Builder class for package manifests."""

    def __init__(self, source: str) -> None:
        """Create new PackageManifestBuilder object.

        Args:
            source:
        """
        self._files: dict[str, set[str]] = collections.defaultdict(set)
        self.source = source

    def add_file(self, file: str) -> None:
        """Add file to the manifest.

        Args:
            file: File name

        """
        base_name = os.path.basename(file)
        _, ext = os.path.splitext(base_name)
        self._files[ext].add(file)

    @property
    def files(self) -> dict[str, set[str]]:
        """Files located inside the package."""
        return dict(self._files)


def get_report_as_str(manifest: list[PackageManifestBuilder],
                      width: int) -> str:
    """Convert the manifest object into a report string."""
    line_sep = "=" * width
    title = "Manifest"
    header = f"{line_sep}" \
             f"\n{title}" \
             f"\n{line_sep}"

    item_messages = []

    for item in manifest:
        item_source = item.source

        component_messages = []
        for ext, files in sorted(item.files.items()):
            component_messages.append(f" * {ext}: {len(files)} file(s)")
        component_messages_text = "\n".join(component_messages)
        item_message = f"{item_source}" \
                       f"\n{component_messages_text}" \
                       f"\n"
        item_messages.append(item_message)

    item_messages_text = "\n".join(item_messages)

    report = f"{header}" \
             f"\n" \
             f"\n{item_messages_text}" \
             f"\n{line_sep}"
    return report
