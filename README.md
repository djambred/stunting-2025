# RUNNING
```bash
docker compose up -d --build
```

# INIT TO CONTAINER
```bash
docker exec -it stunting bash
```
```bash
composer install
cp .env.example .env
php artisan migrate
php artisan migrate:fresh --seed
chmod 777 -R storage/*
```

# LOGIN 
```bash
http://localhost/admin
admin@admin.com
password
```

# TENANT
```bash
http://t1.localhost/admin
admin@tenant.com
password
```


# ADDED CENTRAL DB
```bash
    'central' => [
            'driver' => 'mysql',
            'host' => env('DB_HOST_CENTRAL', 'db_stunting'),
            'port' => env('DB_PORT_CENTRAL', '3306'),
            'database' => env('DB_DATABASE_CENTRAL', 'central_db'),
            'username' => env('DB_USERNAME_CENTRAL', 'root'),
            'password' => env('DB_PASSWORD_CENTRAL', 'p455w0rd'),
            'unix_socket' => env('DB_SOCKET', ''),
            'charset' => 'utf8mb4',
            'collation' => 'utf8mb4_unicode_ci',
            'prefix' => '',
            'strict' => true,
            'engine' => null,
        ],
```

# ADDED SEEDER 
```php
<?php

namespace Database\Seeders;

// use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use App\Models\User;
use App\Models\Tenant;
use Illuminate\Database\Seeder;

class DatabaseSeeder extends Seeder
{
    /**
     * Seed the application's database.
     *
     * @return void
     */
    public function run()
    {
        $user = User::factory()->create([
            'email' => 'admin@admin.com',
            'password' => bcrypt('password')
        ]);

        $tenant1 = Tenant::create(['id' => 't1']);
        $tenant1->domains()->create(['domain' => 't1.localhost']);

        $tenant2 = Tenant::create(['id' => 't2']);
        $tenant2->domains()->create(['domain' => 't2.localhost']);

        Tenant::all()->runForEach(function () {
            User::factory()->create([
                'email' => 'admin@tenant.com',
                'password' => bcrypt('password')
            ]);
        });
    }
}
```