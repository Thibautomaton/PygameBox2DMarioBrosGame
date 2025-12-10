from wsgiref.util import request_uri

PPM = 30

TARGET_FPS = 60

STEP = 1/TARGET_FPS

WIDTH = 2050
HEIGHT = 900

def pixelsToWorld(P):
    world_x = P[0]/PPM
    world_y = (-P[1]+HEIGHT)/PPM
    return world_x, world_y

def worldToPixels(P):
    screen_x = P[0]*PPM
    screen_y = -P[1]*PPM + HEIGHT

    return screen_x, screen_y

def scalarPixelsToWorld(val):
    return val/PPM

def scalarWorldToPixels(val):
    return val*PPM


class Camera:
    def __init__(self, screen_width, screen_height, ppm=30):
        self.ppm = ppm  # pixels per meter
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.target = None  # the body to follow (usually the player)

    def follow(self, body):
        """Set which Box2D body the camera follows."""
        self.target = body

    def world_to_screen(self, world_pos):
        """Convert Box2D world coords (meters) → pygame screen coords (pixels)."""
        if self.target is None:
            raise ValueError("Camera has no target. Call camera.follow(body).")

        # Camera center in world coords (meters)
        cam_x, cam_y = self.target.body.position

        # Convert to screen coords
        screen_x = (world_pos[0] - cam_x) * self.ppm + self.screen_width // 2
        screen_y = self.screen_height // 2 - (world_pos[1] - cam_y) * self.ppm
        return int(screen_x), int(screen_y)

    def parallax_screen(self, world_pos, depth=0.5):
        """
        Convert world coords to screen coords with parallax.
        depth=1.0 → normal (foreground, moves fully with camera)
        depth=0.0 → static background (doesn't move at all)
        """
        if self.target is None:
            raise ValueError("Camera has no target. Call camera.follow(body).")

        cam_x, cam_y = self.target.body.position
        screen_x = (world_pos[0] - cam_x * depth) * self.ppm + self.screen_width // 2
        screen_y = self.screen_height // 2 - (world_pos[1] - cam_y * depth) * self.ppm
        return int(screen_x), int(screen_y)

    def screen_to_world(self, screen_pos):
        """Convert pygame screen coords (pixels) → Box2D world coords (meters)."""
        if self.target is None:
            raise ValueError("Camera has no target. Call camera.follow(body).")

        cam_x, cam_y = self.target.body.position
        screen_x, screen_y = screen_pos

        # Undo the centering and scaling
        world_x = (screen_x - self.screen_width // 2) / self.ppm + cam_x
        world_y = (self.screen_height // 2 - screen_y) / self.ppm + cam_y

        return (world_x, world_y)



    def apply(self, sprite):
        """Update sprite.rect position according to camera view."""
        world_pos = sprite.body.position
        sprite.rect.center = self.world_to_screen(world_pos)

    def apply_sprite(self,sprite ):
        world_pos = sprite.world_pos
        sprite.rect.center = self.world_to_screen(world_pos)