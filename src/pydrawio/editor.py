"""DiagramEditor - Combined editor class using all mixins."""

from .mixins.core import CoreMixin
from .mixins.shapes import ShapesMixin
from .mixins.arrows import ArrowsMixin
from .mixins.icons import IconsMixin
from .mixins.styles import StylesMixin
from .mixins.themes import ThemesMixin
from .mixins.structure import StructureMixin
from .mixins.templates import TemplatesMixin
from .mixins.layout import LayoutMixin


class DiagramEditor(CoreMixin, ShapesMixin, ArrowsMixin, IconsMixin,
                    StylesMixin, ThemesMixin, StructureMixin, TemplatesMixin,
                    LayoutMixin):
    """Full-featured draw.io diagram editor combining all mixins.

    Usage:
        editor = DiagramEditor()
        editor.create()  # or editor.open('diagram.drawio')

        # Add elements
        editor.add_box('box1', 50, 80, 110, 125, 'My Box')
        editor.add_arrow('arrow1', 'box1', 'box2')

        # Style elements
        editor.set_fill_color('box1', '#B4C6E7')
        editor.set_dashed('arrow1')

        # Apply themes
        editor.load_theme('medical')
        editor.apply_theme()

        # Save
        editor.save('output.drawio')
    """

    def __init__(self):
        """Initialize the diagram editor."""
        # Initialize all parent mixins
        CoreMixin.__init__(self)
        ThemesMixin.__init__(self)
        TemplatesMixin.__init__(self)

    def add_themed_box(self, element_id=None, x=0, y=0, width=120, height=60,
                       label="", box_type='box'):
        """Add a box with current theme applied.

        Args:
            element_id: ID for the new element
            x, y: Position
            width, height: Size
            label: Box label
            box_type: 'box', 'box_secondary', or 'sub_box'

        Returns:
            The element ID of the created box
        """
        elem_id = self.add_box(element_id, x, y, width, height, label)

        if self._current_theme and box_type in self._current_theme:
            self.apply_theme_to_element(elem_id, box_type)

        return elem_id

    def add_themed_arrow(self, element_id=None, source_id=None, target_id=None,
                         label="", dashed=False):
        """Add an arrow with current theme applied.

        Args:
            element_id: ID for the new arrow
            source_id: Source element ID
            target_id: Target element ID
            label: Arrow label
            dashed: If True, use dashed style

        Returns:
            The element ID of the created arrow
        """
        if dashed:
            elem_id = self.add_dashed_arrow(element_id, source_id, target_id, label)
            arrow_type = 'arrow_dashed'
        else:
            elem_id = self.add_arrow(element_id, source_id, target_id, label)
            arrow_type = 'arrow'

        if self._current_theme and arrow_type in self._current_theme:
            self.apply_theme_to_element(elem_id, arrow_type)

        return elem_id

    def quick_diagram(self, boxes, arrows):
        """Create a quick diagram from lists of boxes and arrows.

        Args:
            boxes: List of dicts with keys: id, x, y, width, height, label
            arrows: List of dicts with keys: id, source, target, label, dashed

        Returns:
            self for method chaining
        """
        if self.root is None:
            self.create()

        for box in boxes:
            self.add_box(
                box.get('id'),
                box.get('x', 0),
                box.get('y', 0),
                box.get('width', 120),
                box.get('height', 60),
                box.get('label', ''),
                box.get('style')
            )

        for arrow in arrows:
            if arrow.get('dashed'):
                self.add_dashed_arrow(
                    arrow.get('id'),
                    arrow.get('source'),
                    arrow.get('target'),
                    arrow.get('label', '')
                )
            else:
                self.add_arrow(
                    arrow.get('id'),
                    arrow.get('source'),
                    arrow.get('target'),
                    arrow.get('label', '')
                )

        return self
