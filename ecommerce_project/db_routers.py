class MongoRouter:
    """
    Router cho phép app 'products' dùng MongoDB.
    """
    mongo_apps = {'products'}

    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.mongo_apps:
            return 'mongo'
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.mongo_apps:
            return 'mongo'
        return None

    def allow_relation(self, obj1, obj2, **hints):
        if (
            obj1._meta.app_label in self.mongo_apps or
            obj2._meta.app_label in self.mongo_apps
        ):
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        # Không migrate các model Mongo vào MySQL
        if app_label in self.mongo_apps:
            return db == 'mongo'
        else:
            return db == 'default'
