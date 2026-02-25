"""LayoutMixin - Layout helpers for draw.io diagrams."""


class LayoutMixin:
    """Mixin providing layout calculation utilities."""

    @staticmethod
    def calculate_lane_positions(num_lanes, start_y=50, lane_height=100, spacing=0):
        """Calculate Y positions for horizontal swimlanes.

        Args:
            num_lanes: Number of lanes
            start_y: Starting Y position
            lane_height: Height of each lane
            spacing: Gap between lanes

        Returns:
            List of Y positions for each lane
        """
        positions = []
        y = start_y
        for _ in range(num_lanes):
            positions.append(y)
            y += lane_height + spacing
        return positions

    @staticmethod
    def calculate_grid_positions(rows, cols, start_x=50, start_y=50,
                                  cell_width=100, cell_height=60, h_spacing=10, v_spacing=10):
        """Calculate positions for a grid layout.

        Args:
            rows: Number of rows
            cols: Number of columns
            start_x: Starting X position
            start_y: Starting Y position
            cell_width: Width of each cell
            cell_height: Height of each cell
            h_spacing: Horizontal spacing between cells
            v_spacing: Vertical spacing between cells

        Returns:
            2D list of (x, y) tuples: positions[row][col]
        """
        positions = []
        for row in range(rows):
            row_positions = []
            y = start_y + row * (cell_height + v_spacing)
            for col in range(cols):
                x = start_x + col * (cell_width + h_spacing)
                row_positions.append((x, y))
            positions.append(row_positions)
        return positions

    @staticmethod
    def distribute_horizontal(count, start_x, y, total_width, box_width):
        """Distribute boxes horizontally with equal spacing.

        Args:
            count: Number of boxes
            start_x: Starting X position
            y: Y position (same for all)
            total_width: Total width to distribute within
            box_width: Width of each box

        Returns:
            List of (x, y) positions
        """
        if count <= 1:
            return [(start_x, y)]

        # Calculate spacing between boxes
        total_box_width = count * box_width
        total_spacing = total_width - total_box_width
        spacing = total_spacing / (count - 1) if count > 1 else 0

        positions = []
        x = start_x
        for _ in range(count):
            positions.append((x, y))
            x += box_width + spacing

        return positions

    @staticmethod
    def distribute_vertical(count, x, start_y, total_height, box_height):
        """Distribute boxes vertically with equal spacing.

        Args:
            count: Number of boxes
            x: X position (same for all)
            start_y: Starting Y position
            total_height: Total height to distribute within
            box_height: Height of each box

        Returns:
            List of (x, y) positions
        """
        if count <= 1:
            return [(x, start_y)]

        total_box_height = count * box_height
        total_spacing = total_height - total_box_height
        spacing = total_spacing / (count - 1) if count > 1 else 0

        positions = []
        y = start_y
        for _ in range(count):
            positions.append((x, y))
            y += box_height + spacing

        return positions

    @staticmethod
    def center_in_area(box_width, box_height, area_x, area_y, area_width, area_height):
        """Calculate position to center a box within an area.

        Args:
            box_width: Width of the box to center
            box_height: Height of the box to center
            area_x: X position of the containing area
            area_y: Y position of the containing area
            area_width: Width of the containing area
            area_height: Height of the containing area

        Returns:
            (x, y) position for centered box
        """
        x = area_x + (area_width - box_width) / 2
        y = area_y + (area_height - box_height) / 2
        return (x, y)

    @staticmethod
    def align_to_grid(x, y, grid_size=10):
        """Snap coordinates to grid.

        Args:
            x: X coordinate
            y: Y coordinate
            grid_size: Grid cell size

        Returns:
            (x, y) snapped to grid
        """
        return (
            round(x / grid_size) * grid_size,
            round(y / grid_size) * grid_size
        )

    @staticmethod
    def calculate_swimlane_layout(num_lanes, num_columns,
                                   start_x=50, start_y=80,
                                   lane_height=100, label_width=100,
                                   content_width=800, box_width=120, box_height=50):
        """Calculate full swimlane layout with lanes and content boxes.

        Args:
            num_lanes: Number of horizontal lanes
            num_columns: Number of content columns per lane
            start_x: Starting X position
            start_y: Starting Y position
            lane_height: Height of each lane
            label_width: Width of lane label column
            content_width: Total width for content area
            box_width: Width of content boxes
            box_height: Height of content boxes

        Returns:
            dict with:
                - lane_backgrounds: [(x, y, width, height), ...]
                - lane_labels: [(x, y, width, height), ...]
                - content_positions: [[{x, y, width, height}, ...], ...] (per lane)
                - total_width: Total diagram width
                - total_height: Total diagram height
        """
        lane_backgrounds = []
        lane_labels = []
        content_positions = []

        total_width = start_x + label_width + content_width
        total_height = start_y + num_lanes * lane_height

        # Calculate spacing between content boxes
        content_start_x = start_x + label_width + 10
        available_width = content_width - 20  # 10px padding each side

        if num_columns > 1:
            col_spacing = (available_width - num_columns * box_width) / (num_columns - 1)
        else:
            col_spacing = 0

        for lane_idx in range(num_lanes):
            lane_y = start_y + lane_idx * lane_height

            # Lane background
            lane_backgrounds.append((
                start_x, lane_y,
                label_width + content_width, lane_height
            ))

            # Lane label
            lane_labels.append((
                start_x, lane_y,
                label_width, lane_height
            ))

            # Content boxes for this lane
            lane_content = []
            box_y = lane_y + (lane_height - box_height) / 2  # Vertically centered

            for col_idx in range(num_columns):
                box_x = content_start_x + col_idx * (box_width + col_spacing)
                lane_content.append({
                    'x': box_x,
                    'y': box_y,
                    'width': box_width,
                    'height': box_height
                })

            content_positions.append(lane_content)

        return {
            'lane_backgrounds': lane_backgrounds,
            'lane_labels': lane_labels,
            'content_positions': content_positions,
            'total_width': total_width,
            'total_height': total_height,
            'content_start_x': content_start_x,
            'col_spacing': col_spacing
        }
