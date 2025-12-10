import math
import pygame
from settings import *
from Box2D.b2 import polygonShape


def _angle_diff(target, current):
    """Smallest signed angle difference (radians) in [-pi, pi]."""
    d = (target - current + math.pi) % (2*math.pi) - math.pi
    return d


class MovingThing(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h, world):
        super().__init__()

        self.sprites = []

        self.x  = x
        self.y = y
        self.w = w
        self.h= h

        self.type = "MovingThing"
        self.ground_contacts =0
        self.feet_contacts = 0

        self.display_surface = pygame.display.get_surface()

        self.color = (0, 0, 175)

        self.body = world.CreateDynamicBody(
            position = pixelsToWorld((self.x, self.y)),
            userData = self
        )

        box2dW = scalarPixelsToWorld(self.w/2)
        box2dH = scalarPixelsToWorld(self.h/2)


        ps = polygonShape(
            box = (box2dW, box2dH)
        )

        self.body.CreateFixture(
            shape = ps,
            friction = 0.01,
            density = 0.5,
            restitution = 0
        )

        sensor_height = 0.05  # in meters
        sensor_half_w = scalarPixelsToWorld(self.w / 2) - 0.2
        sensor_half_h = sensor_height / 2

        self.feet_sensor = self.body.CreateFixture(
            shape=polygonShape(box=(sensor_half_w, sensor_half_h, (0, scalarPixelsToWorld(-self.h/2)), 0)),
            isSensor=True
        )

        self.angle_error_integral = 0

        self.ground_contacts = 0
        self.ground_normal = (0.0, 1.0)  # world 'up' by default
        self.body.angularDamping = 5.0

        self.speed=5


    def update_ground_normal(self):
        """Average feet contact normals; call this every frame AFTER world.Step()."""
        if self.ground_contacts == 0:
            # No feet contact → aim to world up
            self.ground_normal = (0.0, 1.0)

            return

        sum_x = 0.0
        sum_y = 0.0
        count = 0

        # Scan contacts involving the player body
        for ce in self.body.contacts:
            c = ce.contact

            if not c.touching:
                continue

            a = c.fixtureA
            b = c.fixtureB

            # Only consider contacts that involve the feet sensor AND a ground body
            player_involved = (a.body == self.body) or (b.body == self.body)

            if not player_involved:
                continue

            if (a == self.feet_sensor or b == self.feet_sensor):
                continue


            other = b if a.body == self.body else a
            other_type = getattr(other.body.userData, "type", None)

            if other_type != "ground":
                continue

            wm = c.worldManifold
            nx, ny = wm.normal  # unit vector

            # Box2D normal points from fixtureA -> fixtureB.
            # If feet is A, the normal points feet->ground. Invert so it points ground->feet (upward).
            if a.body == self.body:
                nx, ny = -nx, -ny

            sum_x += nx
            sum_y += ny
            count += 1

        if count > 0:
            # Normalize the average
            mag = math.hypot(sum_x, sum_y)
            if mag > 1e-6:
                self.ground_normal = (sum_x / mag, sum_y / mag)
            else:
                self.ground_normal = (0.0, 1.0)
        else:
            self.ground_normal = (0.0, 1.0)


    def keep_upright(self, dt):

        # if abs(self.body.angle) > math.radians(30):
        #     self.body.angle = 0
        #     self.body.angularVelocity = 0

        nx, ny = self.ground_normal
        desired = math.atan2(-nx, ny)



        current_angle = self.body.angle

        error = _angle_diff(desired, current_angle)

        derivative = self.body.angularVelocity

        self.angle_error_integral += error *dt

        Kp = 100
        Kd = 20
        Ki = 1

        max_torque = 500
        torque = Kp*error - Kd*derivative + Ki *self.angle_error_integral

        torque = max(-max_torque, min(max_torque, torque))
        self.body.ApplyTorque(torque, wake=True)


    @property
    def on_ground(self):
        return self.feet_contacts>0

    #
    # def display(self):
    #     rect_surface = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
    #
    #     pygame.draw.rect(rect_surface, self.color, (0, 0, self.w, self.h))
    #
    #     angle_degrees = math.degrees(self.body.transform.angle)
    #
    #     rotated_surface = pygame.transform.rotate(rect_surface, angle_degrees)
    #
    #     rotated_rect = rotated_surface.get_rect(center=worldToPixels(self.body.transform.position))
    #
    #     self.display_surface.blit(rotated_surface, rotated_rect)
    #
    #     #draw feet
    #     sensor_half_w = self.w / 2
    #     sensor_height_px = scalarWorldToPixels(0.05)  # same as in fixture
    #
    #     sensor_surface = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
    #
    #     color = (255, 0, 0) if self.on_ground else (255, 255, 0)
    #     pygame.draw.rect(sensor_surface, color, (scalarWorldToPixels(0.2), self.h - sensor_height_px, self.w-2*scalarWorldToPixels(0.2), sensor_height_px))
    #
    #
    #     rotated_surface = pygame.transform.rotate(sensor_surface, angle_degrees)
    #
    #     rotated_rect = rotated_surface.get_rect(center=worldToPixels(self.body.position))
    #
    #     self.display_surface.blit(rotated_surface, rotated_rect)

