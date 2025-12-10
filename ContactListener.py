from Box2D import b2ContactListener

from player import Player


class ContactListener(b2ContactListener):
    def __init__(self, player, enemies, game):
        b2ContactListener.__init__(self)
        self.player = player
        self.enemies = enemies
        self.game = game

    def PreSolve(self, contact, oldManifold):
        a = contact.fixtureA.body.userData
        b = contact.fixtureB.body.userData

        #enable the enemies to pass through the floor when killed
        if a in self.enemies and ((getattr(b, "type", None)=="ground" ) or b==self.player):
            if a.dead:
                contact.enabled = False

        elif b in self.enemies and ((getattr(a, "type", None)=="ground") or a==self.player):
            if b.dead:
                contact.enabled = False


    def BeginContact(self, contact):
        a = contact.fixtureA
        b = contact.fixtureB

        bodyA = a.body
        bodyB = b.body

        objA = getattr(bodyA, "userData", None)
        objB = getattr(bodyB, "userData", None)

        wm = contact.worldManifold
        nx, ny = wm.normal

        #when collision is horizontal for an enemy, change direction
        if getattr(objA, "type", None)=="enemy" and getattr(objB, "type", None)=="ground":

            if nx>0.5 or nx<-0.5 and  a == objA.body.fixtures[0]:
                objA.invert_direction()


        elif getattr(objB, "type", None)=="enemy" and getattr(objA, "type", None) == "ground":
            print(objB.feet_contacts)
            if nx>0.5 or nx<-0.5 and b == objB.body.fixtures[0]:
                # normal mostly horizontal
                objB.invert_direction()


        #verify that player is above enemy and feet_contact True -> kill enemy, jump player
        elif objA==self.player and getattr(objB, "type", None)== "enemy":
            if abs(nx)<abs(ny) and self.player.feet_contacts:
                objB.die()
                self.player.jump(7.5)
                self.game.score +=10
            elif abs(nx)>abs(ny):
                self.game.to_create.append(("player", objA, 0.7))

        elif getattr(objA, "type", None)=="enemy" and getattr(objB, "type", None)== "player":
            if abs(nx)<abs(ny) and self.player.feet_contacts:
                objA.die()
                self.player.jump(7.5)
                self.game.score +=10
            elif abs(nx)>abs(ny):
                self.game.to_create.append(("player", objB, 0.7))

        elif getattr(objA, "type", None)=="player" and getattr(objB, "type", None)[0:5]=="block":
            if abs(nx)<abs(ny) and objA.y>objB.y:
                self.game.to_create.append(("block",objB))
                #objB.deblock(objB.x, objB.y, self.game.coin_group)
                print("contact1")

        elif getattr(objA, "type", None)[0:5]=="block" and getattr(objB, "type", None)=="player":
            if abs(nx)<abs(ny) and objA.y<objB.y:
                #objA.deblock(objA.x, objA.y, self.game.coin_group)
                self.game.to_create.append(("block", objA))
                print("contact!!")

        if isinstance(objA, Player) and getattr(objB, "type", "") == "champ":
            self.game.to_create.append(("player", objA, 1.3))
            self.game.main_group.remove(objB)
            self.game.to_delete.append(("champ", objB))

        elif isinstance(objB, Player) and getattr(objA, "type", "") == "champ":
            self.game.to_create.append(("player", objB, 1.3))
            self.game.main_group.remove(objA)
            self.game.to_delete.append(("champ", objA))



        #increment player feetcontact
        if a == self.player.feet_sensor or b == self.player.feet_sensor:
            other = b if a == self.player.feet_sensor else a
            other_type = getattr(other.body.userData, "type", None)
            if other_type == "ground" or other_type=="enemy":
                self.player.feet_contacts += 1

        #increment enemy feetcontact
        for enemy in self.enemies:
            if a == enemy.feet_sensor or b == enemy.feet_sensor:
                other = b if a == enemy.feet_sensor else a
                other_type = getattr(other.body.userData, "type", None)
                if other_type == "ground":
                    enemy.feet_contacts += 1
                    break




        # Check if player body is in contact
        body_involved = (a.body == self.player.body) or (b.body == self.player.body)
        if not body_involved:
            return

        # Identify the other body
        other = b.body if a.body == self.player.body else a.body
        other_type = getattr(other.userData, "type", None)

        # Check if it's ground
        if other_type == "ground":
            self.player.ground_contacts += 1


    def EndContact(self, contact):
        a = contact.fixtureA
        b = contact.fixtureB
        if a == self.player.feet_sensor or b == self.player.feet_sensor:
            other = b if a == self.player.feet_sensor else a
            other_type = getattr(other.body.userData, "type", None)
            if other_type == "ground" or other_type=="enemy":
                self.player.feet_contacts = max(0, self.player.feet_contacts - 1)

        for enemy in self.enemies:
            if a == enemy.feet_sensor or b == enemy.feet_sensor:
                other = b if a == enemy.feet_sensor else a
                other_type = getattr(other.body.userData, "type", None)
                if other_type == "ground":
                    enemy.feet_contacts = max(0, enemy.feet_contacts-1)
                    break

                # defeat enemy -> enemy=="dead" animation

        body_involved = (a.body == self.player.body) or (b.body == self.player.body)
        if not body_involved:
            return

        other = b.body if a.body == self.player.body else a.body
        other_type = getattr(other.userData, "type", None)

        if other_type == "ground":
            self.player.ground_contacts -= 1